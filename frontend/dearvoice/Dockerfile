# 1단계: node로 빌드만 하고
FROM node:22 AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
# API 주소를 비워두면 /api 로 요청함 -> nginx가 백엔드로 넘겨줌
ENV VITE_SERVER_API_URL=""
RUN npm run build

# 2단계: 빌드 결과물만 nginx에 올림 (node는 최종 이미지에 안 들어감)
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
