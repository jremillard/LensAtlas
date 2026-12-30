# Zoom lens, 12 elements, 5.95 to 28.14 mm, f/2.68 to 4.77

- lens: US7777967B2/embodiment-7
- source: US7777967B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 28.14
- f_number: 2.68 to 4.77
- half_field_deg: 39.28 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera device and personal digital
assistant". It has 12 elements and 4 aspheric surfaces. The focal length is 5.95 to 28.14 mm at
f/2.68 to 4.77, with a half field of 39.28 to 9.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.68 | 39.28 | 30.01 | 1 | 1.43 | 3.1 | 0.994103 |
| 2 | 12.9 | not given | not given | 10.37 | 2.99 | 1.98 | 9.44 | 0.990015 |
| 3 | 28.14 | 4.77 | 9.65 | 1 | 7.83 | 2.16 | 22.64 | 0.991286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.978 | 0.93 | 1.7725 / 49.62 | element 1 |
| 2 | 8.549 | 5.59 | air |  |
| 3 | 1210.07 | 1.21 | 1.7725 / 49.62 | element 2 |
| 4 | 9.994 | 0.8 | air | asphere |
| 5 | 16.142 | 2.59 | 1.84666 / 23.78 | element 3 |
| 6 | 61.279 | d6 | air |  |
| 7 | 14.226 | 2.03 | 1.5841 / 30.45 | element 4, asphere |
| 8 | 14.545 | 0.1 | air |  |
| 9 | 11.649 | 3.99 | 1.72825 / 28.32 | element 5 |
| 10 | 7.716 | 3 | 1.48749 / 70.44 | element 6 |
| 11 | -100 | 0.1 | air |  |
| 12 | 9.398 | 2.48 | 1.5168 / 64.2 | element 7, asphere |
| 13 | 330.01 | d13 | air |  |
| 14 | infinity | 1.35 | air | stop |
| 15 | 37.327 | 0.8 | 1.607 / 27 | element 8, asphere |
| 16 | 6.977 | 5.32 | air |  |
| 17 | 17.884 | 2.7 | 1.5168 / 64.2 | element 9 |
| 18 | -10 | 0.8 | 1.835 / 42.98 | element 10 |
| 19 | -58.098 | d19 | air |  |
| 20 | 16.582 | 0.8 | 1.48749 / 70.44 | element 11 |
| 21 | 17.198 | 1.66 | 1.84666 / 23.78 | element 12 |
| 22 | 47.987 | d22 | air |  |
| 23 | infinity | 0.93 | 1.54892 / 69.31 |  |
| 24 | infinity | 0.8 | air |  |
| 25 | infinity | 0.5 | 1.5 / 64 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.92903E-04 | -1.22795E-06 | 3.57951E-09 | -2.02836E-10 |
| 7 | 0 | -9.82733E-06 | -2.63596E-07 | 1.21776E-09 | -2.35612E-11 |
| 12 | 0 | -1.28128E-04 | -8.59852E-07 | -7.26439E-09 | -7.00848E-11 |
| 15 | 0 | 2.18288E-05 | 1.01616E-06 | -9.34034E-08 | 4.76202E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 12.9 | mm | 0.0516 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 28.14 | mm | 0.113 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
