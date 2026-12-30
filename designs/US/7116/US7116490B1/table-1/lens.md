# Zoom lens, 7 elements, 7.53 to 21.6 mm, f/3.65 to 6.81

- lens: US7116490B1/table-1
- source: US7116490B1
- example: Table 1 and the two tables behind it in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.53 to 21.6
- f_number: 3.65 to 6.81
- half_field_deg: 29.7 to 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Aiptek International Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 7.53 to 21.6 mm at f/3.65 to 6.81, with a half field of 29.7
to 11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 7.53 | 3.65 | 29.7 | 12.3 | 0.5 | 0.4410836 |
| 2 | 12.94 | 4.86 | 18.3 | 5.23 | 4.36 | 0.3122797 |
| 3 | 21.6 | 6.81 | 11.1 | 1.3 | 10.49 | 0.1236439 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.477 | 1 | 1.72824 / 28.4 | element 1 |
| 2 | 5.352 | 2.15 | air |  |
| 3 | -23.302 | 1 | 1.6453 / 55.8 | element 2 |
| 4 | 13.484 | 0.11 | air |  |
| 5 | 9.531 | 2.17 | 1.80517 / 25.4 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.140784 | 1.92 | 1.49175 / 57.5 | element 4, asphere |
| 9 | -23.083711 | 0.1 | air | asphere |
| 10 | 21 | 1.9 | 1.50679 / 56.8 | element 5 |
| 11 | -7.579 | 3.01 | 1.80517 / 25.4 | element 6 |
| 12 | -74.662 | 8.51 | air |  |
| 13 | -9.698561 | 1 | 1.58546 / 29.9 | element 7, asphere |
| 14 | -29.97097 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51679 / 64.1 | plate |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.6 | 1.51632 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 5.18684E-04 | 1.52252E-04 | -2.55142E-05 | 7.69051E-06 | -1.34692E-06 | 1.59174E-07 | -7.72594E-09 |
| 9 | 0 | 1.04124E-03 | 3.05539E-04 | -8.93235E-05 | 2.73637E-05 | -4.77924E-06 | 5.00281E-07 | -2.15897E-08 |
| 13 | 0 | -8.76392E-03 | 6.88844E-04 | -1.08332E-04 | 5.51689E-06 | 0 | 0 | 0 |
| 14 | 0 | -7.39172E-03 | 8.09028E-04 | -1.26342E-04 | 1.29557E-05 | -8.77444E-07 | 3.69356E-08 | -6.616E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.53 | mm | 0.0301 | printed | Table 1 and the two tables behind it in text.md |
| f_2 | focal length | position 2 | 12.94 | mm | 0.0518 | printed | Table 1 and the two tables behind it in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | Table 1 and the two tables behind it in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surfaces; the radius here is one over it.
- The table was read by an AI from the text of the patent and traced before it was taken.
