class Question:

    def __init__(self, question, answer, topic):
        self.question = question
        self.answer = answer
        self.topic = topic

    def display_question(self):
        print(self.question)

    def check_answer(self, user_answer):
        raise NotImplementedError(
            "Subclass must implement check_answer()"
        )

class MCQ(Question):

    def __init__(self, question, options, answer, topic):
        super().__init__(question, answer, topic)
        self.options = options

    def display_question(self):
        print(self.question)

        for i, option in enumerate(self.options):
            print(f"{chr(65 + i)}. {option}")

    def check_answer(self, user_answer):

        user_answer = user_answer.strip().upper()

        correct_option = self.answer.upper()

        if user_answer == correct_option:
            return True

        if user_answer in [
            option.upper() for option in self.options
        ]:
            correct_index = ord(correct_option) - 65

            return (
                user_answer ==
                self.options[correct_index].upper()
            )

        return False

def create_question(data):

    question_type = data["type"]

    if question_type == "MCQ":

        return MCQ(
            data["question"],
            data["options"],
            data["answer"],
            data["topic"]
        )

    elif question_type == "TrueFalse":

        return TrueFalse(
            data["question"],
            data["answer"],
            data["topic"]
        )

    else:
        raise ValueError("Unknown question type")

class TrueFalse(Question):

    def check_answer(self, user_answer):

        user_answer = user_answer.strip().lower()
        correct_answer = self.answer.strip().lower()

        if user_answer in ["t", "true"]:
            user_answer = "true"

        elif user_answer in ["f", "false"]:
            user_answer = "false"

        return user_answer == correct_answer