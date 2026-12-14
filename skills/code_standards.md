## Project structure
Use package-by-feature:

```
com.company.app.<feature>/
├── controller/
├── service/
├── repository/
├── model/      (JPA entities)
└── dto/
```

Shared code goes in the `config`, `exception` and `common` packages.

## Layers
- Controller: handles HTTP only, no business logic.
- Service: holds business logic.
- Repository: data access only.
- Controllers never use repositories directly and never return entities. They return DTOs.

## Code rules
- Use constructor injection only. Never use field `@Autowired`.
- Use Java records for request and response DTOs.
- Validate request bodies with `@Valid` and Bean Validation annotations.
- Use plural nouns in URLs, for example `/api/v1/books`.
- Return correct status codes: 201 for create, 204 for delete, 404 when not found.

## Error handling
Use one global `@RestControllerAdvice` with custom exceptions such as `ResourceNotFoundException`.
Return errors in one format: `timestamp`, `status`, `error`, `message`, `path`.

## Style
- Classes in PascalCase, methods and variables in camelCase.
- No wildcard imports, no unused imports, no commented-out code.
- Log with SLF4J, and never log passwords or tokens.

## Build setup
- Use Maven with the Spring Boot parent POM, Java 17, and `spring-boot-starter-web`.
- Include `spring-boot-starter-test` in the POM so tests can run later.