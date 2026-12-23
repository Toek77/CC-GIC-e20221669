# Cloud Lab 7 - Developing RESTful Microservices with API Gateway and DynamoDB

**Student:** TAK TOEK  
**Student ID:** e20221669  
**Region:** US East (N. Virginia) - `us-east-1`

## Objective

Build a REST API that retrieves and stores fruit records. API Gateway uses the IAM role `LabRole` to call DynamoDB directly. The integration requires no Lambda function.

## 1. DynamoDB table

I created the `Fruits` table with two string keys. The partition key, `Name`, groups fruits by name. The sort key, `Color`, distinguishes fruits with the same name. This lets the table store both a green apple and a red apple. Each item also has a `Flavor` attribute.

![Active Fruits table and primary key](images/01-dynamodb-table.png)

I entered the initial records in the DynamoDB console after CloudShell failed to retrieve credentials. A scan returned all three records. The included [population script](populate_table.py) writes the same records with Boto3.

| Name | Color | Flavor |
| --- | --- | --- |
| Apple | Green | Sour |
| Apple | Red | Sweet |
| Lemon | Yellow | Sour |

![Scan showing all three fruit records](images/02-dynamodb-items.png)

## 2. REST API and integration

The Regional REST API, `FruitsAPI`, exposes two methods.

| Request | DynamoDB action | Purpose |
| --- | --- | --- |
| `GET /fruit/{name}?color=Red` | `GetItem` | Read one item using both key values |
| `POST /fruit` | `PutItem` | Write an item from a JSON body |

![Resources and methods in FruitsAPI](images/03-api-resources.png)

The GET mapping template reads the path parameter `name` and required query parameter `color`. It builds the DynamoDB key using `Name` and `Color` with the string type marker `S`. API Gateway sends the resulting request to DynamoDB using HTTP POST.

![GET integration request and mapping template](images/04-get-mapping-template.png)

## 3. Deployment and tests

The deployment stage is `v1`. The stage Invoke URL is the base URL for both scripts.

![Stage v1 and Invoke URL](images/07-stage.png)

### Add a fruit

The `AddFruit` model describes three string properties. The POST template maps them to the DynamoDB attributes `Name`, `Color` and `Flavor`. [add_fruit.py](add_fruit.py) sends this payload and then retrieves the same item to verify the write.

```json
{"name": "Grapes", "color": "Green", "flavor": "Sour"}
```

A successful PutItem can return an empty JSON object. The follow-up GET checks that the green grapes have the flavor `Sour`.

![POST payload and verification of green grapes](images/05-post-request.png)

### Retrieve a fruit

[get_fruit.py](get_fruit.py) requests `GET /fruit/Apple?color=Red`. The expected flavor is `Sweet`. Changing the color to `Green` selects the other apple, whose flavor is `Sour`.

![GET response for the red apple](images/06-get-request.png)

## 4. Reproduce the lab

Use Python 3 with Boto3 and Requests. The population script uses the AWS credentials supplied by CloudShell or a local AWS profile. Set `FRUITS_API_URL` to the stage Invoke URL if it differs from the default in the scripts.

```bash
python3 populate_table.py
python3 get_fruit.py
python3 add_fruit.py
```

## Conclusion

The composite key allows multiple colors of the same fruit to coexist. The mapping templates translate ordinary HTTP parameters and JSON fields into the typed values DynamoDB expects.

