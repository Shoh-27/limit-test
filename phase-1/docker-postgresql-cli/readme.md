# 🐘 Docker PostgreSQL (CLI only)

## Kun 2 – Docker CLI Service

### Maqsad
Docker CLI orqali PostgreSQL container ishga tushirish (documentation ishlatmasdan).

### Ishga tushirish buyrug‘i

```bash
docker run -d \
  --name postgresql \
  -e POSTGRES_USER=admin \
  -e POSTGRES_PASSWORD=secret123 \
  -e POSTGRES_DB=test_db \
  -p 5432:5432 \
  postgres:16
