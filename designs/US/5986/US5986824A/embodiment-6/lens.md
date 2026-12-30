# Lithography lens for 248 nm, NA 0.75, 1/6, embodiment 6

- lens: US5986824A/embodiment-6
- source: US5986824A
- example: Table 6, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.16666666666666666
- numerical_aperture: 0.75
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

- Object at a distance of 89.999552 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.125.
- Field: image heights up to 12.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18 | 1.508379 |  |
| 2 | -745.2904 | 5.09716 | air |  |
| 3 | 2342.00009 | 19.125028 | 1.508379 |  |
| 4 | -854.70979 | 12.825201 | air |  |
| 5 | 817.57896 | 30.207887 | 1.508379 |  |
| 6 | -414.93378 | 10.871081 | air |  |
| 7 | 2039.05662 | 28.226525 | 1.508379 |  |
| 8 | 2818.691 | 9.454032 | air |  |
| 9 | 285.05581 | 25.927719 | 1.508379 |  |
| 10 | -665.84767 | 1 | air |  |
| 11 | 767.78583 | 18 | 1.508379 |  |
| 12 | 132.37008 | 27.955235 | air |  |
| 13 | -236.86721 | 15 | 1.508379 |  |
| 14 | 191.25161 | 37.928806 | air |  |
| 15 | -791.09721 | 15 | 1.508379 |  |
| 16 | 224.59475 | 37.929917 | air |  |
| 17 | -157.04025 | 18 | 1.508379 |  |
| 18 | -1079.53655 | 11.826387 | air |  |
| 19 | -294.54443 | 30.769347 | 1.508379 |  |
| 20 | -201.06562 | 2.592464 | air |  |
| 21 | -9677.04152 | 29.267049 | 1.508379 |  |
| 22 | -319.51813 | 1.00706 | air |  |
| 23 | 1962.2397 | 39.738084 | 1.508379 |  |
| 24 | -283.60825 | 1 | air |  |
| 25 | 695.46761 | 31.057099 | 1.508379 |  |
| 26 | -659.58952 | 1 | air |  |
| 27 | 278.17502 | 23.575259 | 1.508379 |  |
| 28 | 601.73767 | 1 | air |  |
| 29 | 179.36905 | 39.079209 | 1.508379 |  |
| 30 | 315.04616 | 5.874136 | air |  |
| 31 | 456.40944 | 20 | 1.508379 |  |
| 32 | 130.01252 | 39.099604 | air |  |
| 33 | -268.44922 | 15 | 1.508379 |  |
| 34 | 187.75455 | 40.877553 | air |  |
| 35 | -136.60523 | 20 | 1.508379 |  |
| 36 | -4331.45504 | 13.651359 | air |  |
| 37 | -453.60931 | 51.999923 | 1.508379 |  |
| 38 | -203.41377 | 24.843442 | air |  |
| 39 | infinity | 10 | air | stop |
| 40 | infinity | 34.378807 | 1.508379 |  |
| 41 | -348.9234 | 1 | air |  |
| 42 | 2057.12906 | 29.336095 | 1.508379 |  |
| 43 | -580.91177 | 1 | air |  |
| 44 | 496.18013 | 18 | 1.508379 |  |
| 45 | 251.86125 | 8.953525 | air |  |
| 46 | 310.44638 | 58.642212 | 1.508379 |  |
| 47 | -467.65134 | 1 | air |  |
| 48 | 259.50668 | 31.108896 | 1.508379 |  |
| 49 | 680.82655 | 1 | air |  |
| 50 | 157.96591 | 33.020975 | 1.508379 |  |
| 51 | 257.65307 | 1 | air |  |
| 52 | 88.77525 | 43.133057 | 1.508379 |  |
| 53 | 63.07355 | 32.135146 | air |  |
| 54 | 144.71375 | 24.132059 | 1.508379 |  |
| 55 | -5976.83822 | 1 | air |  |
| 56 | 1704.01504 | 12.5 | 1.508379 |  |
| 57 | 55.24015 | 1 | air |  |
| 58 | 49.37543 | 30.861956 | 1.508379 |  |
| 59 | 2613.326 | 12.990918 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.1666666667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 24.6 mm.
- With NA 0.75 the path difference on the axis is 0.041 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
