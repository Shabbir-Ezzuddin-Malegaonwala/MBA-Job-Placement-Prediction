# MBA Placement Predictor

Predicts whether an MBA student will be placed on campus from their marks, stream and work experience, using logistic regression.

![Screenshot](docs/screenshot.png)

## Run it

You need Python 3.13.

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5005.

## Accuracy

Average of 5-fold cross-validation, where each record is scored by a model that never saw it:

- Accuracy: 0.870
- ROC AUC: 0.938

The data covers 215 students from one campus, so treat the result as a rough guide.

## Train it again

```bash
python train.py
```

This reads `data/job_placement.csv`, prints the scores above and saves `model.joblib`.

## Tests

```bash
pip install pytest
python -m pytest
```

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `fields.py` | The questions on the form |
| `train.py` | Trains and scores the model |
| `notebooks/exploration.ipynb` | The first experiments that led to this app |

## Licence

Code: MIT, © 2026 Shabbir Ezzuddin Malegaonwala. The data set is a public one and belongs to its authors.
