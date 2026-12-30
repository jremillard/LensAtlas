# Zoom lens, 17 elements, 14.4 to 23.3 mm, f/2.91

- lens: US12578561B2/example-1
- source: US12578561B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.4 to 23.3
- f_number: 2.91
- half_field_deg: 57.6 to 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 14.4 to 23.3 mm at f/2.91, with a half field of 57.6 to 42.4 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.6 | 1.6 | 17.64 | 11.32 | 21.139906 |
| 2 | not given | not given | not given | 1.41 | 7.99 | 9.18 | 26.390669 |
| 3 | not given | not given | not given | 1.29 | 4.4 | 8.09 | 29.260867 |
| 4 | 23.3 | 2.91 | 42.4 | 0.35 | 1.5 | 5.95 | 34.119095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 577.31 | 3 | 1.58887 / 61.1 | element 1, asphere |
| 2 | 16.5 | 11.57 | air | asphere |
| 3 | 50.25 | 2 | 1.82098 / 42.5 | element 2 |
| 4 | 27.05 | 12.09 | air | asphere |
| 5 | -43.22 | 1.5 | 1.49782 / 82.6 | element 3 |
| 6 | 58.13 | 0.2 | air |  |
| 7 | 39.37 | 5.42 | 1.673 / 38.2 | element 4 |
| 8 | 1346.43 | d8 | air |  |
| 9 | 8106.07 | 3.06 | 1.66382 / 27.4 | element 5 |
| 10 | -101.81 | d10 | air |  |
| 11 | 38.33 | 2.3 | 1.963 / 24.1 | element 6 |
| 12 | 20.48 | 5.15 | 1.64769 / 33.7 | element 7 |
| 13 | 291.48 | d13 | air |  |
| 14 | 23.67 | 1.2 | 1.84666 / 23.7 | element 8 |
| 15 | 17.23 | 5.92 | 1.5168 / 64.1 | element 9 |
| 16 | 505.08 | 1.12 | air |  |
| 17 | infinity | 2.83 | air | stop |
| 18 | -50.94 | 1.2 | 1.95375 / 32.3 | element 10 |
| 19 | 23.48 | 5.62 | 1.84666 / 23.7 | element 11 |
| 20 | -62.85 | 0.4 | air |  |
| 21 | infinity | -0.3 | air |  |
| 22 | 24.3 | 6.05 | 1.49782 / 82.6 | element 12 |
| 23 | -54.67 | 0.2 | air |  |
| 24 | 50.54 | 1.2 | 1.83481 / 42.7 | element 13 |
| 25 | 17.41 | 4.82 | 1.49782 / 82.6 | element 14 |
| 26 | 120.47 | 0.2 | air |  |
| 27 | 32.87 | 6.32 | 1.49782 / 82.6 | element 15 |
| 28 | -19.7 | 1.2 | 1.83481 / 42.7 | element 16 |
| 29 | 82.19 | 5.21 | air |  |
| 30 | -59.71 | 3.5 | 1.860999 / 37 | element 17, asphere |
| 31 | -59.99 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.2E-05 | -1.77E-08 | 1.69E-11 | -8.86E-15 | 1.98E-18 |
| 2 | -1 | 7.01E-06 | 2.78E-08 | 3.97E-11 | -5.16E-13 | 6.21E-16 |
| 4 | 0.363 | 1.35E-05 | -1.71E-09 | 5.11E-11 | 3.88E-13 | 1.19E-18 |
| 30 | 0 | -2.05E-05 | -5.87E-08 | 3E-10 | -3.42E-12 | 7.38E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 23.3 | mm | 0.0932 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2 and 3.
- Positions 2 and 3: the patent prints focal lengths of 16.00 and 18.00 mm. The spaces give 18.0 and
  20.0 mm, the numbers printed in its fourth example, so these two are misprints.
