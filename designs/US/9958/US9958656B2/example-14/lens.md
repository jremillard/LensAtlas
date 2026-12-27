# Telephoto lens, 18 elements, 7.14 mm, f/2.88

- lens: US9958656B2/example-14
- source: US9958656B2
- example: Example 14, TABLE-US-00014 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.88
- half_field_deg: 7.35
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 18 elements and 5 aspheric surfaces. The focal length is 7.14 mm at f/2.88, with a
half field of 7.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.362 | 2.7 | 1.72916 / 54.68 | element 1 |
| 2 | 23 | 5.579 | air |  |
| 3 | 18.657 | 3 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 8.746 | 7.312 | air | asphere |
| 5 | 25.098 | 1.5 | 1.83481 / 42.73 | element 3 |
| 6 | 13.5 | 8.125 | air |  |
| 7 | -32.995 | 1.15 | 1.437 / 95.1 | element 4 |
| 8 | 38.632 | 0.15 | air |  |
| 9 | 28.275 | 4.956 | 1.883 / 40.76 | element 5 |
| 10 | -193.097 | 21.767 | air |  |
| 11 | 31.624 | 0.7 | 1.91082 / 35.25 | element 6 |
| 12 | 12.969 | 3.594 | 1.64769 / 33.79 | element 7 |
| 13 | -133.506 | 1.889 | air |  |
| 14 | infinity | 4.271 | air | stop |
| 15 | 101.29 | 2.592 | 1.603 / 65.44 | element 8 |
| 16 | -23.885 | 0.15 | air |  |
| 17 | -48.621 | 0.7 | 1.90366 / 31.32 | element 9 |
| 18 | 37.619 | 0.1 | air |  |
| 19 | 30.861 | 2 | 1.8081 / 22.76 | element 10 |
| 20 | -579.945 | 0.484 | air |  |
| 21 | -68.856 | 0.764 | 1.91082 / 35.25 | element 11 |
| 22 | 43.33 | 3.713 | air |  |
| 23 | 15.72 | 2.968 | 1.55332 / 71.68 | element 12, asphere |
| 24 | 120.947 | 0.711 | air | asphere |
| 25 | 18.07 | 1 | 1.788 / 47.37 | element 13 |
| 26 | 10.3 | 4.564 | 1.497 / 81.61 | element 14 |
| 27 | 60.64 | 0.257 | air |  |
| 28 | 23.341 | 4.348 | 1.437 / 95.1 | element 15 |
| 29 | -16.478 | 0.481 | air |  |
| 30 | -43.048 | 1.245 | 1.6935 / 53.21 | element 16 |
| 31 | 17.204 | 4.243 | 1.437 / 95.1 | element 17 |
| 32 | -17.826 | 0 | air |  |
| 33 | -17.826 | 1 | 1.58313 / 59.38 | element 18 |
| 34 | -61.648 | 16.07 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.7542 | -3.0409E-05 | 1.3575E-07 | -5.0553E-10 | 1.0318E-12 | -9.4843E-16 |
| 4 | -0.8734 | -1.4228E-05 | 2.2343E-07 | -1.4788E-09 | 5.7129E-12 | -2.2319E-14 |
| 23 | 0 | 2.7188E-06 | 1.9412E-07 | 1.2265E-09 | 3.5889E-11 | -4.4041E-14 |
| 24 | 0 | 5.5623E-05 | 3.5115E-07 | 2.6658E-09 | 4.0641E-11 | 0 |
| 34 | 0 | 1.1607E-04 | 5.7905E-07 | -3.1882E-09 | 9.8985E-11 | -7.9302E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 7.35 deg | 10.25 | mm | 0.205 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.920968). The patent means something else, or the number was misread.
