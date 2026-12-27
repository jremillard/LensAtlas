# Zoom lens, 18 elements, 22.75 to 39.94 mm

- lens: US10663842B2/table-3
- source: US10663842B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.75 to 39.94
- f_number: not given
- half_field_deg: 0.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image projection
apparatus". It has 18 elements and 2 aspheric surfaces. The focal length is 22.75 to 39.94 mm, with
a half field of 0.04 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d17 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.75 | not given | not given | 30.14 | 2.5 | 4.01 | 41.36 | 5.56 | 6.3 | 8.26 |
| 2 | 39.94 | not given | 0.044 | 6.92 | 18.42 | 15.31 | 5.92 | 2 | 18.28 | 31.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 468.6 | 3 | 1.516 / 64.14 | element 1, asphere |
| 2 | 46.55 | 11.52 | air |  |
| 3 | 49.28 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 37.26 | 14.71 | air |  |
| 5 | -368.58 | 2.1 | 1.497 / 81.54 | element 3 |
| 6 | 70.94 | 8.98 | air |  |
| 7 | -43.56 | 2 | 1.497 / 81.54 | element 4 |
| 8 | 768.82 | 2 | air |  |
| 9 | 284 | 6.37 | 1.694 / 50.81 | element 5 |
| 10 | -68.34 | d10 | air |  |
| 11 | 89.65 | 5.22 | 1.678 / 55.34 | element 6 |
| 12 | -150.3 | d12 | air |  |
| 13 | 64.33 | 5.88 | 1.717 / 29.52 | element 7 |
| 14 | -118.57 | 1.84 | 1.805 / 25.46 | element 8 |
| 15 | 236.69 | d15 | air |  |
| 16 | -534.01 | 1.6 | 1.717 / 47.93 | element 9 |
| 17 | 50.74 | d17 | air | stop |
| 18 | infinity | 7.19 | air |  |
| 19 | -34.96 | 1.6 | 1.606 / 43.71 | element 10 |
| 20 | -208.44 | 0.75 | air |  |
| 21 | 107.46 | 5.49 | 1.808 / 22.76 | element 11 |
| 22 | -64.68 | d22 | air |  |
| 23 | -235.06 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 58.66 | 7.54 | 1.516 / 64.14 | element 13 |
| 25 | -58.66 | 1 | air |  |
| 26 | -424.2 | 8.42 | 1.607 / 56.82 | element 14 |
| 27 | -29.25 | 1.9 | 1.855 / 24.8 | element 15 |
| 28 | -86.96 | d28 | air |  |
| 29 | 145.43 | 9.12 | 1.439 / 94.66 | element 16 |
| 30 | -43.56 | 2 | air |  |
| 31 | -42.7 | 2.25 | 1.673 / 38.15 | element 17 |
| 32 | -79 | d32 | air |  |
| 33 | 83.91 | 4.58 | 1.946 / 18 | element 18 |
| 34 | 274.51 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.16896E-06 | -4.15299E-09 | 5.37865E-12 | -6.25089E-15 | 5.43666E-18 | -2.78033E-21 |
| 3 | 0 | -3.32174E-06 | 6.96215E-10 | -7.14958E-13 | -1.72774E-17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 72.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.94 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 72.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 72.1238). The patent means something else, or the number was misread.
