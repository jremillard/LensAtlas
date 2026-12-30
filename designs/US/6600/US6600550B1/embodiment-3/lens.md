# Lithography lens for 365 nm, NA 0.52, embodiment 3

- lens: US6600550B1/embodiment-3
- source: US6600550B1
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.52
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for steppers with the i line of mercury (365 nm), by Nikon, from the patent
"Exposure apparatus, a photolithography method, and a device manufactured by the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 108.671 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.13.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2014.189 | 18 | 1.61265 |  |
| 2 | 296.824 | 5.634 | air |  |
| 3 | 317.104 | 37.032 | 1.46393 |  |
| 4 | -628.56 | 1 | air |  |
| 5 | 484.71 | 28.619 | 1.61548 |  |
| 6 | -998.956 | 1 | air |  |
| 7 | 283.13 | 29.908 | 1.61548 |  |
| 8 | 7410.218 | 1 | air |  |
| 9 | 233.039 | 22.251 | 1.61265 |  |
| 10 | 136.798 | 20.152 | air |  |
| 11 | 393.096 | 24.589 | 1.61548 |  |
| 12 | -774.973 | 1 | air |  |
| 13 | 5200 | 15 | 1.46393 |  |
| 14 | 129.927 | 23.576 | air |  |
| 15 | -729.461 | 15.068 | 1.46393 |  |
| 16 | 194.388 | 36.002 | air |  |
| 17 | -219.245 | 15.371 | 1.46393 |  |
| 18 | 385.617 | 30.884 | air |  |
| 19 | -123.476 | 15 | 1.61265 |  |
| 20 | -2462.517 | 4.749 | air |  |
| 21 | 72079.272 | 44.358 | 1.46393 |  |
| 22 | -164.365 | 1.04 | air |  |
| 23 | -430.639 | 26.909 | 1.61548 |  |
| 24 | -227.56 | 1 | air |  |
| 25 | -107138.971 | 28.305 | 1.61548 |  |
| 26 | -417.327 | 1 | air |  |
| 27 | 318.244 | 36.396 | 1.61548 |  |
| 28 | -5130.548 | 1.252 | air |  |
| 29 | 217.233 | 34.322 | 1.61548 |  |
| 30 | 800.147 | 1.027 | air |  |
| 31 | 198.579 | 25.327 | 1.46393 |  |
| 32 | 365.795 | 5.187 | air |  |
| 33 | 495.017 | 16.558 | 1.61548 |  |
| 34 | 123.56 | 31.738 | air |  |
| 35 | -408.905 | 15.466 | 1.61265 |  |
| 36 | 223.379 | 29.466 | air |  |
| 37 | -144.209 | 15.023 | 1.61265 |  |
| 38 | -1282.715 | 45.782 | air |  |
| 39 | infinity | 23.833 | air | stop |
| 40 | -648.777 | 28.616 | 1.46393 |  |
| 41 | -213.845 | 1.095 | air |  |
| 42 | 1004.569 | 37.827 | 1.46393 |  |
| 43 | -306.465 | 2.196 | air |  |
| 44 | 546.948 | 30.975 | 1.61548 |  |
| 45 | -836.559 | 13.854 | air |  |
| 46 | -331.552 | 18.523 | 1.61265 |  |
| 47 | -640.3 | 1 | air |  |
| 48 | 253.111 | 41.066 | 1.46393 |  |
| 49 | -3935.806 | 1 | air |  |
| 50 | 231.463 | 26.916 | 1.46393 |  |
| 51 | 463.993 | 12.973 | air |  |
| 52 | 157.799 | 34.93 | 1.46393 |  |
| 53 | 616.457 | 5.379 | air |  |
| 54 | 1269.284 | 15.127 | 1.61265 |  |
| 55 | 100.172 | 13.803 | air |  |
| 56 | 104.074 | 37.36 | 1.46393 |  |
| 57 | infinity | 16.576 | air |  |
| 58 | 704.105 | 15.29 | 1.46393 |  |
| 59 | 129.344 | 5.677 | air |  |
| 60 | 85.802 | 26.186 | 1.46393 |  |
| 61 | 359.698 | 25.136 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.52. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 42 mm.
- With NA 0.52 the path difference on the axis is 0.039 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
