# Lithography lens for 248 nm, NA 0.7, 1/6, embodiment 3

- lens: US5986824A/embodiment-3
- source: US5986824A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.16666666666666666
- numerical_aperture: 0.7
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Large NA projection lens system with aplanatic lens element for excimer laser
lithography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.

## System

- Object at a distance of 83.000535 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11667.
- Field: image heights up to 13.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 686.53294 | 30.020013 | 1.508379 |  |
| 2 | -789.25424 | 16.381386 | air |  |
| 3 | 825.77271 | 28.77149 | 1.508379 |  |
| 4 | -957.97485 | 9.84748 | air |  |
| 5 | 469.23834 | 27.958027 | 1.508379 |  |
| 6 | -845.15494 | 4.630522 | air |  |
| 7 | 386.57088 | 27.224381 | 1.508379 |  |
| 8 | -886.11409 | 1.545138 | air |  |
| 9 | 431.03419 | 18 | 1.508379 |  |
| 10 | 122.78504 | 26.080468 | air |  |
| 11 | -254.74058 | 15 | 1.508379 |  |
| 12 | 155.17391 | 33.737108 | air |  |
| 13 | infinity | 15 | 1.508379 |  |
| 14 | 183.75734 | 32.313791 | air |  |
| 15 | -142.80488 | 18 | 1.508379 |  |
| 16 | -1397.70303 | 11.225352 | air |  |
| 17 | -327.93839 | 30.327165 | 1.508379 |  |
| 18 | -193.6369 | 1.282399 | air |  |
| 19 | infinity | 26.198878 | 1.508379 |  |
| 20 | -306.33348 | 1.309771 | air |  |
| 21 | 1885.14284 | 26.43691 | 1.508379 |  |
| 22 | -406.54026 | 1.423718 | air |  |
| 23 | 1331.44028 | 32.03812 | 1.508379 |  |
| 24 | -322.51451 | 1 | air |  |
| 25 | 284.43218 | 25 | 1.508379 |  |
| 26 | 957.16807 | 1.007163 | air |  |
| 27 | 183.81954 | 39.315171 | 1.508379 |  |
| 28 | 497.43587 | 5.551074 | air |  |
| 29 | 1281.23768 | 20 | 1.508379 |  |
| 30 | 123.65372 | 29.06713 | air |  |
| 31 | -352.61413 | 15 | 1.508379 |  |
| 32 | 164.3728 | 41.880423 | air |  |
| 33 | -116.25358 | 20 | 1.508379 |  |
| 34 | -1829.99324 | 15.473388 | air |  |
| 35 | -493.43834 | 51.20686 | 1.508379 |  |
| 36 | -186.63942 | 22.310679 | air |  |
| 37 | infinity | 10.565356 | air | stop |
| 38 | infinity | 31.752369 | 1.508379 |  |
| 39 | -327.73859 | 1 | air |  |
| 40 | 2176.29725 | 26.543695 | 1.508379 |  |
| 41 | -524.29479 | 1 | air |  |
| 42 | 435.91369 | 25 | 1.508379 |  |
| 43 | 238.64932 | 11.986236 | air |  |
| 44 | 311.03251 | 48.311508 | 1.508379 |  |
| 45 | -480.92179 | 1 | air |  |
| 46 | 255.95846 | 27.554266 | 1.508379 |  |
| 47 | 698.32815 | 1 | air |  |
| 48 | 156.1597 | 29.378737 | 1.508379 |  |
| 49 | 264.1131 | 1 | air |  |
| 50 | 87.94823 | 43.250545 | 1.508379 |  |
| 51 | 62.76432 | 30.385263 | air |  |
| 52 | 189.89004 | 25.024362 | 1.508379 |  |
| 53 | 1764.06457 | 1.018225 | air |  |
| 54 | 311.01556 | 12.5 | 1.508379 |  |
| 55 | 55.17186 | 1 | air |  |
| 56 | 48.57761 | 28.624116 | 1.508379 |  |
| 57 | 1036.92348 | 12.535329 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.1666666667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 26.6 mm.
- With NA 0.7 the path difference on the axis is 0.13 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
