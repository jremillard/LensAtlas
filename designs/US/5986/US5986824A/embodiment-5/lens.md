# Lithography lens for 248 nm, NA 0.75, 1/6, embodiment 5

- lens: US5986824A/embodiment-5
- source: US5986824A
- example: Table 5, in text.md
- type: lithography, lenses
- elements: 28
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

- Object at a distance of 71.016502 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.125.
- Field: image heights up to 12.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3338.89001 | 33.440578 | 1.508379 |  |
| 2 | -931.2644 | 8.077128 | air |  |
| 3 | 1245.87524 | 18.150612 | 1.508379 |  |
| 4 | -744.70563 | 11.500645 | air |  |
| 5 | 832.60043 | 26.814523 | 1.508379 |  |
| 6 | -416.15394 | 60.350391 | air |  |
| 7 | 384.62746 | 21.466492 | 1.508379 |  |
| 8 | -587.15594 | 1.089732 | air |  |
| 9 | 441.01405 | 18 | 1.508379 |  |
| 10 | 129.05904 | 25.930803 | air |  |
| 11 | -232.69179 | 15 | 1.508379 |  |
| 12 | 183.0579 | 36.840682 | air |  |
| 13 | -917.27699 | 15 | 1.508379 |  |
| 14 | 238.16579 | 36.625151 | air |  |
| 15 | -152.52785 | 18 | 1.508379 |  |
| 16 | -1046.99539 | 12.218797 | air |  |
| 17 | -302.6581 | 31.044362 | 1.508379 |  |
| 18 | -198.20593 | 2.963764 | air |  |
| 19 | -7370.05267 | 29.309043 | 1.508379 |  |
| 20 | -320.66612 | 1.000236 | air |  |
| 21 | 1834.94337 | 39.804199 | 1.508379 |  |
| 22 | -283.31357 | 1.000226 | air |  |
| 23 | 702.91397 | 31.346751 | 1.508379 |  |
| 24 | -632.6115 | 1.000595 | air |  |
| 25 | 275.26836 | 23.703982 | 1.508379 |  |
| 26 | 596.24592 | 1.05373 | air |  |
| 27 | 179.64731 | 39.202258 | 1.508379 |  |
| 28 | 296.1163 | 6.058015 | air |  |
| 29 | 425.1667 | 20 | 1.508379 |  |
| 30 | 129.92978 | 39.141856 | air |  |
| 31 | -264.40669 | 15 | 1.508379 |  |
| 32 | 188.84477 | 40.71205 | air |  |
| 33 | -137.73996 | 20 | 1.508379 |  |
| 34 | -4161.43153 | 13.590591 | air |  |
| 35 | -446.12102 | 51.92115 | 1.508379 |  |
| 36 | -205.56137 | 24.603102 | air |  |
| 37 | infinity | 10.199246 | air | stop |
| 38 | -43575.40387 | 34.491487 | 1.508379 |  |
| 39 | -347.78848 | 1.000611 | air |  |
| 40 | 1716.00967 | 30.282995 | 1.508379 |  |
| 41 | -583.94661 | 1 | air |  |
| 42 | 502.57123 | 18 | 1.508379 |  |
| 43 | 251.51241 | 9.555855 | air |  |
| 44 | 311.10062 | 58.377416 | 1.508379 |  |
| 45 | -477.56182 | 1.020901 | air |  |
| 46 | 255.98196 | 32.102703 | 1.508379 |  |
| 47 | 714.08305 | 1.000511 | air |  |
| 48 | 161.75319 | 32.376955 | 1.508379 |  |
| 49 | 264.19226 | 1 | air |  |
| 50 | 89.01024 | 42.876801 | 1.508379 |  |
| 51 | 63.57882 | 31.802371 | air |  |
| 52 | 155.74622 | 23.957055 | 1.508379 |  |
| 53 | -4223.48247 | 1.000102 | air |  |
| 54 | 1653.47339 | 12.5 | 1.508379 |  |
| 55 | 58.83075 | 1 | air |  |
| 56 | 51.61167 | 31.453942 | 1.508379 |  |
| 57 | 2904.36295 | 13.017161 | air |  |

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
- With NA 0.75 the path difference on the axis is 0.017 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
