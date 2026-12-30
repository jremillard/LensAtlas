# Lithography lens for 248 nm, NA 0.7, 1/5, embodiment 2

- lens: US5986824A/embodiment-2
- source: US5986824A
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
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

- Object at a distance of 93.027179 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.14.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 923.68847 | 32.884158 | 1.508379 |  |
| 2 | -871.82519 | 1.776398 | air |  |
| 3 | 632.88634 | 25.434973 | 1.508379 |  |
| 4 | -1288.29011 | 4.447108 | air |  |
| 5 | 410.82864 | 26.476197 | 1.508379 |  |
| 6 | -929.3477 | 2.996166 | air |  |
| 7 | 410.89235 | 25.116886 | 1.508379 |  |
| 8 | -782.81214 | 1.267534 | air |  |
| 9 | 406.23497 | 18 | 1.508379 |  |
| 10 | 127.85902 | 29.38351 | air |  |
| 11 | -243.42152 | 15 | 1.508379 |  |
| 12 | 169.69809 | 29.715261 | air |  |
| 13 | -508.90206 | 15 | 1.508379 |  |
| 14 | 235.75989 | 31.297688 | air |  |
| 15 | -158.85054 | 18 | 1.508379 |  |
| 16 | -1060.47496 | 11.270207 | air |  |
| 17 | -282.03861 | 30.972735 | 1.508379 |  |
| 18 | -196.54331 | 2.119368 | air |  |
| 19 | -6442.28405 | 30.787957 | 1.508379 |  |
| 20 | -316.19995 | 5.613636 | air |  |
| 21 | 1012.57685 | 48.879033 | 1.508379 |  |
| 22 | -303.40473 | 1.621908 | air |  |
| 23 | 745.69984 | 37.631034 | 1.508379 |  |
| 24 | -509.10262 | 1 | air |  |
| 25 | 313.72364 | 25.012254 | 1.508379 |  |
| 26 | 848.17044 | 1.01441 | air |  |
| 27 | 193.27335 | 41.293845 | 1.508379 |  |
| 28 | 344.43306 | 6.466632 | air |  |
| 29 | 555.26885 | 20 | 1.508379 |  |
| 30 | 130.47146 | 41.962588 | air |  |
| 31 | -212.30607 | 15 | 1.508379 |  |
| 32 | 207.935 | 46.594157 | air |  |
| 33 | -141.71386 | 20 | 1.508379 |  |
| 34 | -1674.51801 | 14.041062 | air |  |
| 35 | -455.23762 | 50.202048 | 1.508379 |  |
| 36 | -203.65392 | 20.36347 | air |  |
| 37 | infinity | 10.000108 | air | stop |
| 38 | infinity | 33.13606 | 1.508379 |  |
| 39 | -349.42949 | 1 | air |  |
| 40 | 2227.68336 | 27.41735 | 1.508379 |  |
| 41 | -603.16014 | 1 | air |  |
| 42 | 395.80099 | 25.195047 | 1.508379 |  |
| 43 | 256.68864 | 14.444922 | air |  |
| 44 | 400.24129 | 48.850312 | 1.508379 |  |
| 45 | -482.73107 | 1.000123 | air |  |
| 46 | 285.09018 | 30.083426 | 1.508379 |  |
| 47 | 888.29325 | 1.000464 | air |  |
| 48 | 171.37066 | 32.094321 | 1.508379 |  |
| 49 | 296.5878 | 1.011712 | air |  |
| 50 | 96.81538 | 44.53657 | 1.508379 |  |
| 51 | 70.56045 | 34.77683 | air |  |
| 52 | 223.65924 | 25.137915 | 1.508379 |  |
| 53 | -1744.71713 | 1.021066 | air |  |
| 54 | 786.92219 | 12.5 | 1.508379 |  |
| 55 | 71.81958 | 1.02313 | air |  |
| 56 | 59.44372 | 35.076328 | 1.508379 |  |
| 57 | 1833.95718 | 16.554548 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 52 is printed as 233.65924. 223.65924 is used. Only so do the rays
  meet in one point.
- Field: the image field has a diameter of 31.2 mm.
- With this correction the path difference on the axis at NA 0.7 is 0.021 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
