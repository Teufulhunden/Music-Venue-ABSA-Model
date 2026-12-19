# Music Venues: Aspect-Based Sentiment Analysis

A dataset and model development project focused on **Aspect-Based Sentiment Analysis (ABSA)** for music venue reviews.

The project aims to provide an annotated dataset and an accompanying fine-tuned machine learning model capable of identifying explicit aspects of music venues and classifying the sentiment expressed toward each aspect.

The long-term goal is to develop a reusable, pretrained-for-the-task model that can be used to analyze music venue reviews without requiring users to train their own classifier from scratch.

## Dataset

The dataset consists of music venue reviews annotated for explicit aspect terms and their associated sentiment.

### Annotation Schema

Each explicit aspect term is assigned a sentiment label based strictly on the reviewer's expressed attitude, rather than an annotator's personal assessment of the aspect's quality, convenience, or value.

The dataset uses the following sentiment categories:

- **Positive:** The reviewer expresses praise, satisfaction, or approval toward an aspect. Examples include compliments about a venue's acoustics, atmosphere, sound system, or staff.
- **Negative:** The reviewer expresses dissatisfaction, frustration, or criticism toward an aspect. This includes sarcastic remarks where the underlying meaning is negative.
- **Neutral:** The reviewer provides objective descriptions, practical advice, or logistical information without expressing approval or dissatisfaction. This includes observations such as the presence of stairs or cash-only parking, as well as aspects the reviewer explicitly mentions not experiencing.

If a sentence expresses both positive and negative sentiment toward the same aspect, annotators may assign a separate **Conflict** label or use **Neutral** to maintain a simpler three-class classification scheme.

### Annotation Process

- **Annotators:** 2
- **Quality Review:** 1 additional reviewer
- **Annotation approach:** Human-annotated and AI assisted aspect-level sentiment labels.

## Model Development

An accompanying machine learning model is planned as part of this project.

The intended approach is to use **[SetFit](https://huggingface.co/docs/setfit/index)** to fine-tune a pretrained Sentence Transformer model on the annotated dataset.

The resulting model will aim to:
- Identify sentiment associated with explicit music venue aspects.
- Classify aspect-level sentiment as Positive, Negative, or Neutral.
- Provide a reusable model checkpoint for downstream ABSA applications.
- Support inference on previously unseen music venue reviews.

Model training, evaluation, and publication will be incorporated as development progresses.

## Intended Use

This project is intended for:
- Training and evaluating ABSA models.
- Research into sentiment analysis within the live music and entertainment industry.
- Analyzing customer opinions about individual music venue attributes.
- Developing automated tools for extracting structured feedback from music venue reviews.

## Project Status

<Currently in development>

The dataset and annotation schema form the foundation of the project. Model training, evaluation, and release are planned future components.
