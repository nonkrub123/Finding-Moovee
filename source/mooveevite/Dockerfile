FROM node:26

WORKDIR /usr/source/mooveevite

# 1. Dependencies only: reruns when these files change
COPY package.json package-lock.json ./
RUN npm ci

# 2. Your code
COPY . .

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]