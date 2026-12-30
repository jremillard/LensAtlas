# Lithography lens for 365 nm, NA 0.52, embodiment 2

- lens: US6600550B1/embodiment-2
- source: US6600550B1
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 29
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

- Object at a distance of 118.644 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.13.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 941.026 | 22.5 | 1.61265 |  |
| 2 | 272.099 | 3.595 | air |  |
| 3 | 284.53 | 40.119 | 1.61548 |  |
| 4 | -566.773 | 1 | air |  |
| 5 | 360.087 | 28.872 | 1.46393 |  |
| 6 | -1929.907 | 1 | air |  |
| 7 | 238.718 | 30.104 | 1.46393 |  |
| 8 | 2940.465 | 1 | air |  |
| 9 | 204.278 | 22 | 1.61548 |  |
| 10 | 120.726 | 17.69 | air |  |
| 11 | 309.472 | 20.146 | 1.61548 |  |
| 12 | 137.672 | 20.805 | air |  |
| 13 | 11217.354 | 18.11 | 1.46393 |  |
| 14 | 177.433 | 25.429 | air |  |
| 15 | -208.043 | 21.55 | 1.46393 |  |
| 16 | 431.365 | 30.552 | air |  |
| 17 | -124.35 | 15.425 | 1.61265 |  |
| 18 | -1043.973 | 2.023 | air |  |
| 19 | -9400.162 | 44.515 | 1.46393 |  |
| 20 | -163.499 | 1.973 | air |  |
| 21 | -504.731 | 29.105 | 1.61548 |  |
| 22 | -228.074 | 1 | air |  |
| 23 | -43550.511 | 28.097 | 1.61548 |  |
| 24 | -429.738 | 1 | air |  |
| 25 | 523.375 | 28.582 | 1.61548 |  |
| 26 | -2096.842 | 1 | air |  |
| 27 | 192.75 | 40.981 | 1.61548 |  |
| 28 | 918.472 | 2.7 | air |  |
| 29 | 198.092 | 27.472 | 1.46393 |  |
| 30 | 424.625 | 5.627 | air |  |
| 31 | 720.205 | 20.495 | 1.61548 |  |
| 32 | 115.447 | 32.914 | air |  |
| 33 | -432.333 | 16.404 | 1.61265 |  |
| 34 | 225 | 26.952 | air |  |
| 35 | -147.283 | 17.48 | 1.61265 |  |
| 36 | -1349.913 | 43.313 | air |  |
| 37 | infinity | 25.663 | air | stop |
| 38 | -568.842 | 31.885 | 1.46393 |  |
| 39 | -206.204 | 1 | air |  |
| 40 | 1210.297 | 32.85 | 1.46393 |  |
| 41 | -360.352 | 1 | air |  |
| 42 | 403.19 | 37.256 | 1.61548 |  |
| 43 | -694.368 | 10.901 | air |  |
| 44 | -352.861 | 21 | 1.61265 |  |
| 45 | -1232.232 | 1 | air |  |
| 46 | 372.482 | 40.567 | 1.46393 |  |
| 47 | -619.531 | 1 | air |  |
| 48 | 210.349 | 31.297 | 1.46393 |  |
| 49 | 610.517 | 1 | air |  |
| 50 | 155.645 | 34.48 | 1.46393 |  |
| 51 | 516.374 | 7.004 | air |  |
| 52 | 2022.223 | 17 | 1.61265 |  |
| 53 | 111.072 | 7.677 | air |  |
| 54 | 140.438 | 42.404 | 1.46393 |  |
| 55 | infinity | 10.415 | air |  |
| 56 | 1005.087 | 28.938 | 1.47458 |  |
| 57 | 104.792 | 2.188 | air |  |
| 58 | 76.55 | 28.113 | 1.46393 |  |
| 59 | 1934.993 | 25.189 | air |  |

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
- With NA 0.52 the path difference on the axis is 0.005 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
