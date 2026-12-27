# Ames house price explorer

How much better can six home features predict a sale price than one fixed guess? On 341 sales in 2010, the model cut mean absolute error by **62%** compared with the median price from earlier sales.

## Try it

**[Open the live house price explorer](https://rishi1v.github.io/ames-house-prices/)**

### Run offline

Choose **Code → Download ZIP**, extract the folder and open **index.html** in a browser. The demo works offline. Adjust the sliders to see how the fitted model responds. Reset returns to a 1,500 ft² home built in 1975 with a predicted price of **$167,348**.

## How well did it work?

| Method | Mean absolute error on 2010 sales |
| --- | ---: |
| Predict the 2006–2009 median every time | $52,386 |
| Ridge regression on log price | $19,807 |

The median absolute error was $14,479. Half the predictions were within about that amount of the sale price. Neither metric gives an error bound for a particular house.

## Method

1. Split by sale year. Train on 2,589 sales from 2006–2009 and reserve all 341 records from 2010 for evaluation.
2. Use above-ground living area, lot size, construction year, overall quality, garage capacity and basement area. Fill gaps with training medians and standardize with training statistics.
3. Fit ridge regression with a fixed penalty of 10 on the standardized slopes. Modeling log price keeps predictions positive after exponentiation.
4. Convert the coefficients back to input units and export them with the evaluation results to `model.js`. The browser needs no server or Python installation.

## Reproduce

From the extracted project directory, with Python 3.11 or newer and a virtual environment active, run

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python train.py
```

The tests run offline. Training downloads a [pinned CSV](https://github.com/hiftekhar/ames-dataset/blob/6633152e0dd914e44c725469d1594ebaead20050/AmesHousing.csv). To use a local copy, run `python train.py path/to/AmesHousing.csv`. Refresh the demo after retraining.

## Data and limits

[Dean De Cock’s Ames Housing data](https://doi.org/10.1080/10691898.2011.11889627) covers sales in Ames, Iowa. Prices are historical US dollars. The model omits neighborhood and many details of condition. Extreme combinations of slider values may represent homes rarely seen in training. This is a learning project and should not be used for current property valuations.
