FROM docker.io/library/python:3.14.4-slim
RUN apt-get update && apt-get install -y curl
RUN pip install uv
WORKDIR /home/paris
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen
ENV PATH="/home/paris/.venv/bin:$PATH"
COPY . .
RUN bash ./install.sh
CMD ["bash", "bin/run.sh"]
