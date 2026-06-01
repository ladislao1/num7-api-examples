# num7 API examples

> REST API для определения оператора российского мобильного номера с учетом MNP.

[num7.ru](https://num7.ru/) помогает определить текущего оператора, регион, признак переноса номера, MCC/MNC и машинный `operator_slug` по российскому номеру телефона. Сервис подходит для SMS routing, CRM enrichment, billing pre-checks, antifraud и внутренних телеком-интеграций.

## Быстрый старт

Демо-эндпоинт не требует ключа и подходит для ручной проверки:

```bash
curl "https://num7.ru/v1/demo?phone=+79261234567"
```

Для интеграции используйте API-ключ и основной эндпоинт:

```bash
curl "https://num7.ru/v1/lookup?phone=+79261234567" \
  -H "X-API-Key: $NUM7_API_KEY"
```

Пример ответа:

```json
{
  "phone": "+79261234567",
  "operator": "МегаФон",
  "operator_slug": "megafon",
  "operator_inn": "7812014560",
  "region": "Москва и Московская область",
  "mnp_ported": false,
  "mcc": 250,
  "mnc": 2,
  "found": true
}
```

## Batch lookup

Пакетная проверка принимает до 300 номеров за запрос:

```bash
curl "https://num7.ru/v1/lookup" \
  -H "X-API-Key: $NUM7_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"phones":["+79261234567","89031234567"]}'
```

Если нужен только короткий идентификатор оператора для маршрутизации, используйте `/v1/operator`.

## Примеры

- [curl](examples/curl.sh)
- [Python](examples/python_lookup.py)
- [Node.js](examples/node_lookup.mjs)

## Документация

- API docs: https://num7.ru/docs/lookup-api/
- MNP API: https://num7.ru/mnp-api/
- SMS routing: https://num7.ru/sms-routing-mnp/
- CRM enrichment: https://num7.ru/crm-phone-enrichment/
- Статистика базы MNP: https://num7.ru/stats/mnp/

## Что сервис не делает

num7 не определяет владельца номера и не возвращает ФИО, паспортные данные, адрес, баланс, тариф, IMSI, IMEI, геолокацию, историю звонков или содержимое сообщений. Это технический lookup оператора и нумерационного плана, а не people-search сервис.

## Контакты

- Site: https://num7.ru/
- Email: info@num7.ru
- Telegram: https://t.me/ladislao1
