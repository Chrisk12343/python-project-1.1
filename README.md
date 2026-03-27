 Aircraft Classification ML App

A machine learning application that classifies aircraft as either bombers or fighters based on physical characteristics using a Decision Tree classifier.

## Description

This project uses scikit-learn to build a simple machine learning model that predicts aircraft type (bomber or fighter) based on two features:
- **Wing Span**: The distance from wing tip to wing tip
- **Fuselage Length**: The length of the aircraft body

## Features

- Decision Tree classification model
- Training data based on real aircraft characteristics
- Simple prediction interface for classifying unknown aircraft

## Requirements

- Python 3.x
- scikit-learn

## Installation

Install the required dependencies using pip:

```bash
pip install scikit-learn
```

## Usage

Run the application:

```bash
python Main.py
```

The script will:
1. Train the model using the provided aircraft dataset (bombers and fighters)
2. Make predictions on two example aircraft
3. Classify them as either bomber (1) or fighter (0)

## Example Output

```
predict a plane that has a wing span of 20 and length of fs of 25
[0]  # Classified as Fighter

predict a plane that has a wing span of 38 and length of fs of 43
[1]  # Classified as Bomber
```

## Model Details

- **Algorithm**: Decision Tree Classifier
- **Training Samples**: 6 aircraft (3 bombers, 3 fighters)
- **Features**: Wing span and fuselage length
- **Output**: 0 = Fighter, 1 = Bomber

## Notes

The training data used in this project consists of aircraft with different physical characteristics that help distinguish bombers from fighters. The predictions made are based on an unseen dataset to test the model's generalization.
