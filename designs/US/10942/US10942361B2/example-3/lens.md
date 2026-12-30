# Fast portrait lens, 14 elements, 100 mm, f/1.46

- lens: US10942361B2/example-3
- source: US10942361B2
- example: Numerical data 3, table 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100.0
- f_number: 1.46
- half_field_deg: 12.21
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens by Canon with a medium long focal length for a full-frame camera. The second member with
the stop moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 1.46 | 12.21 | infinity | 19.384 | 3 |
| 2 | 99.19 | not given | not given | 4106 | 16.355 | 6.029 |
| 3 | 95.76 | not given | not given | 706 | 2.5 | 19.884 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.7213 | 10.8178 | 1.59349 / 67.00 |  |
| 2 | 249.8665 | 0.5 | air |  |
| 3 | 72.9663 | 12.0622 | 1.43875 / 94.66 |  |
| 4 | -425.5839 | 2 | 1.65412 / 39.68 |  |
| 5 | 70.559 | d5 | air |  |
| 6 | 61.3718 | 5.5 | 1.89286 / 20.36 |  |
| 7 | 124.5569 | 0.5 | air |  |
| 8 | 32.7351 | 11 | 1.43875 / 94.66 |  |
| 9 | 196.9214 | 2.8412 | air |  |
| 10 | 74.4943 | 2 | 1.85478 / 24.80 | asphere |
| 11 | 24.6139 | 8.7546 | air |  |
| 12 | infinity | 7.2975 | air | stop |
| 13 | -75.8069 | 1.5 | 1.65412 / 39.68 |  |
| 14 | 33.7056 | 8 | 1.69680 / 55.53 |  |
| 15 | -56.3206 | 2.2485 | air |  |
| 16 | -31.399 | 1.5 | 1.54814 / 45.78 |  |
| 17 | 132.0308 | 8 | 1.88300 / 40.80 |  |
| 18 | -45.1046 | d18 | air |  |
| 19 | 122.2481 | 4.7 | 1.95375 / 32.32 |  |
| 20 | -160.711 | 1.7 | 1.59551 / 39.24 |  |
| 21 | 58.4894 | 5.7902 | air |  |
| 22 | -79.5321 | 2.3 | 1.54814 / 45.78 | asphere |
| 23 | 74.1827 | 0.5 | air |  |
| 24 | 56.8279 | 6 | 1.88300 / 40.80 |  |
| 25 | 2949.8738 | 14.0824 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.90055E-06 | 1.00991E-10 | -9.37309E-14 | 5.65326E-16 |
| 22 | 0 | -2.99483E-07 | 2.41357E-09 | -2.75377E-12 | 7.35518E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical data 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not mark the stop. Surface 12, the only plane surface between the two halves of
  the second member, is taken as the stop.
- The patent does not print the field. The half field is calculated from the focal length and the
  full-frame image height of 21.64 mm.
- The object distances are measured from surface 1: with them the image stays at the same place.
- The focal lengths for the near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
