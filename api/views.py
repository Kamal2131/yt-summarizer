# api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .utils.transcript import get_transcript
from .utils.vector_store import chunk_and_store_transcript
from .utils.rag_chain import load_rag_chain

class YouTubeChatBotAPIView(APIView):
    def post(self, request):
        url = request.data.get("url")
        question = request.data.get("question")

        if not url or not question:
            return Response({"error": "Missing fields"}, status=400)

        try:
            transcript = get_transcript(url)
            chunk_and_store_transcript(transcript)
            chain = load_rag_chain()
            result = chain.run(question)
            return Response({"answer": result})
        except Exception as e:
            return Response({"error": str(e)}, status=500)
