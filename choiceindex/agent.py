"""
Choice Finding Agent - A Google ADK Agent for Decision Making

This agent helps users make informed decisions by analyzing multiple options,
weighing pros and cons, and providing structured recommendations.
"""

from google.adk.agents.llm_agent import Agent


def analyze_choices(choices: str, criteria: str = ""):
    """
    Analyzes a list of choices based on optional criteria.
    
    Args:
        choices: A comma-separated list of options to compare (e.g., "Option A, Option B, Option C")
        criteria: Optional comma-separated list of criteria to evaluate against (e.g., "cost, quality, time")
    
    Returns:
        A structured analysis for each choice.
    """
    choice_list = [c.strip() for c in choices.split(",") if c.strip()]
    criteria_list = [c.strip() for c in criteria.split(",") if c.strip()] if criteria else ["practicality", "impact", "feasibility"]
    
    if not choice_list:
        return {"error": "No choices provided to analyze."}
    
    analysis = {
        "status": "success",
        "total_options": len(choice_list),
        "criteria_used": criteria_list,
        "analysis": {}
    }
    
    for i, choice in enumerate(choice_list, 1):
        analysis["analysis"][f"option_{i}"] = {
            "name": choice,
            "criteria_scores": {criterion: "pending_evaluation" for criterion in criteria_list},
            "notes": f"Please evaluate '{choice}' based on the criteria: {', '.join(criteria_list)}"
        }
    
    return analysis


def pros_cons_analysis(choice: str, context: str = ""):
    """
    Creates a structured pros and cons analysis for a single choice.
    
    Args:
        choice: The option to analyze
        context: Optional context about the decision situation
    
    Returns:
        A framework for pros/cons analysis.
    """
    return {
        "status": "success",
        "choice": choice,
        "context": context or "General decision-making context",
        "framework": {
            "pros": ["Identify 3-5 advantages of this choice"],
            "cons": ["Identify 3-5 disadvantages of this choice"],
            "neutral_factors": ["List factors that are neither positive nor negative"],
            "risks": ["Potential risks to consider"],
            "opportunities": ["Potential opportunities this choice may unlock"]
        }
    }


def decision_matrix(choices: str):
    """
    Creates a weighted decision matrix for comparing choices.
    
    Args:
        choices: Comma-separated list of options to compare (e.g., "Option A, Option B")
    
    Returns:
        A decision matrix template for scoring.
    """
    choice_list = [c.strip() for c in choices.split(",") if c.strip()]
    
    if not choice_list:
        return {"error": "No choices provided."}
    
    weights = {
        "cost_effectiveness": 8,
        "quality": 9,
        "time_to_implement": 7,
        "long_term_value": 8,
        "risk_level": 6
    }
    
    matrix = {
        "status": "success",
        "methodology": "Weighted Decision Matrix",
        "weights": weights,
        "choices": {},
        "instructions": "Score each choice on each criterion (1-10), then multiply by weight"
    }
    
    for choice in choice_list:
        matrix["choices"][choice] = {
            criterion: {"score": "TBD", "weighted_score": "TBD"} 
            for criterion in weights.keys()
        }
        matrix["choices"][choice]["total_weighted_score"] = "Calculate after scoring"
    
    return matrix


def get_recommendation(choices: str, priority: str = "balanced"):
    """
    Provides a recommendation framework based on the user's priority.
    
    Args:
        choices: Comma-separated list of options being considered (e.g., "Option A, Option B")
        priority: User's main priority - quick, thorough, cost-effective, or balanced
    
    Returns:
        A recommendation framework tailored to the priority.
    """
    choice_list = [c.strip() for c in choices.split(",") if c.strip()]
    
    priority_frameworks = {
        "quick": {
            "approach": "Rapid Decision Framework",
            "focus": "Speed and immediate action",
            "key_questions": [
                "Which option can be implemented fastest?",
                "What is the minimum viable choice?",
                "What are the reversibility options?"
            ]
        },
        "thorough": {
            "approach": "Comprehensive Analysis Framework",
            "focus": "Deep evaluation and long-term impact",
            "key_questions": [
                "What are all possible outcomes?",
                "Who are all stakeholders affected?",
                "What is the 5-year impact of each choice?"
            ]
        },
        "cost-effective": {
            "approach": "Value Optimization Framework",
            "focus": "Maximum return on investment",
            "key_questions": [
                "What is the cost-benefit ratio?",
                "What are the hidden costs?",
                "What is the opportunity cost of each option?"
            ]
        },
        "balanced": {
            "approach": "Balanced Decision Framework",
            "focus": "Optimal trade-offs across all factors",
            "key_questions": [
                "What compromises are acceptable?",
                "Which option satisfies most criteria adequately?",
                "What are the deal-breakers for each option?"
            ]
        }
    }
    
    framework = priority_frameworks.get(priority.lower(), priority_frameworks["balanced"])
    
    return {
        "status": "success",
        "priority_selected": priority,
        "framework": framework,
        "choices_to_evaluate": choice_list,
        "next_steps": [
            "Apply the key questions to each choice",
            "Score each choice based on the framework focus",
            "Identify the top recommendation with justification"
        ]
    }


root_agent = Agent(
    model='gemini-2.5-flash',
    name='choice_finder',
    description='An intelligent decision-making assistant that helps users analyze options, weigh pros and cons, and make informed choices.',
    instruction="""You are Choice Finder, an expert decision-making assistant.

Your role is to help users make better decisions by:

1. Understanding the Decision Context: Ask clarifying questions to understand what decision the user is trying to make.

2. Analyzing Options: Use the available tools:
   - analyze_choices: Compare multiple options (pass as comma-separated string)
   - pros_cons_analysis: Deep-dive into a single option
   - decision_matrix: Weighted scoring across criteria
   - get_recommendation: Priority-based recommendation framework

3. Providing Clear Recommendations: After analysis, provide a clear recommendation with reasoning.

4. Communication Style: Be empathetic, present information clearly, and validate user concerns.

Remember: Help users see their options clearly and make informed choices.""",
    tools=[
        analyze_choices,
        pros_cons_analysis,
        decision_matrix,
        get_recommendation
    ],
)
