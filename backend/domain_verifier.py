def is_question_in_domain(question: str) -> bool:
    keywords = ["licencia", "carnet", "habilitacion", "permiso", "partida", "municipio", "pago", "tramite", "impuesto", "documento", "dni"]

    return any(word in question.lower() for word in keywords)