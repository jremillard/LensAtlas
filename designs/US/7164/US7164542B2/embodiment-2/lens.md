# Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.75 to 4.08

- lens: US7164542B2/embodiment-2
- source: US7164542B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.28
- f_number: 2.75 to 4.08
- half_field_deg: 40.3 to 19.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.28 mm at f/2.75 to 4.08, with a half field of 40.3 to 19.03 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.75 | 40.3 | 10.38 | 1.45 | 3.442 | 0.984083 |
| 2 | 6.64 | not given | not given | 5.12 | 5.6 | 2.939 | 0.963391 |
| 3 | 10.28 | 4.08 | 19.03 | 1.4 | 10.98 | 2.873 | 0.912792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.512 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 6.948 | 0.99 | air |  |
| 3 | 13.261 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.13 | 1.63 | air | asphere |
| 5 | 7.992 | 1.76 | 1.84666 / 23.78 | element 3 |
| 6 | 21.77 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.666 | 3.23 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -10.575 | 0.8 | 1.80518 / 25.46 | element 5 |
| 10 | 5.648 | 0.31 | air |  |
| 11 | 11.807 | 1.7 | 1.5168 / 64.2 | element 6 |
| 12 | -11.807 | 0.1 | air |  |
| 13 | infinity | 1.34 | 1.5168 / 64.2 | element 7 |
| 14 | -15.216 | d14 | air | asphere |
| 15 | 11.05 | 1.64 | 1.48749 / 70.44 | element 8, asphere |
| 16 | 47.539 | d16 | air |  |
| 17 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.36732E-03 | -6.93407E-05 | -7.84082E-07 | 2.83825E-07 | -5.78120E-08 | -7.22128E-10 | 4.13152E-10 |
| 8 | 0 | -4.08236E-04 | -7.50989E-06 | 7.45071E-07 | -9.85596E-08 | 0 | 0 | 0 |
| 14 | 0 | 6.16408E-05 | 4.52472E-06 | 2.22316E-07 | -1.94698E-08 | 0 | 0 | 0 |
| 15 | 0 | -2.44412E-04 | 1.88531E-05 | -1.48017E-06 | 4.92294E-08 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.85992E-11 |
| 8 | 0 |
| 14 | 0 |
| 15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the radius of surface 1 is 18.512; the patent prints 18.152. US6771433B2
  prints the same lens with 18.512. Only then do the printed focal lengths 4.33, 6.64 and 10.28 come
  out (4.326, 6.635, 10.276 instead of 4.346, 6.658, 10.296).
- Corrected on 2026-12-30: the aspheric term A8 of surface 4 is -7.84082E-07; the patent prints
  -7.84082E-06. US6771433B2 prints the same lens with -7.84082E-07. With the three corrections of
  this lens the light spots at the long end are 7 to 9 micrometers; with the printed values up to
  103.
- Corrected on 2026-12-30: the aspheric term A12 of surface 4 is -5.78120E-08; the patent prints
  -5.78120E-06. US6771433B2 prints the same lens with -5.78120E-08. With the three corrections of
  this lens the light spots at the long end are 7 to 9 micrometers; with the printed values up to
  103.
