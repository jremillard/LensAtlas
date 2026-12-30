# Zoom lens, 6 elements, 6.4 to 10.36 mm, f/3.55 to 4.31

- lens: US7619832B2/example-6
- source: US7619832B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 10.36
- f_number: 3.55 to 4.31
- half_field_deg: 29.05 to 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 6 elements and 2
aspheric surfaces. The focal length is 6.4 to 10.36 mm at f/3.55 to 4.31, with a half field of 29.05
to 18.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.4 | 3.55 | 29.05 | 8.44 | 5 | 2.626899 |
| 2 | 8.87 | not given | not given | 3.01 | 6.47 | 2.631658 |
| 3 | 10.36 | 4.31 | 18.9 | 1 | 7.36 | 2.625522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.271 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 8.122 | 3.19 | air |  |
| 3 | infinity | 12 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.61 | air |  |
| 5 | -14.128 | 1.5 | 1.84666 / 23.9 | element 2 |
| 6 | -12.108 | 0.7 | 1.48749 / 70.2 | element 3 |
| 7 | 84.072 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 4.679 | 2.2 | 1.7432 / 49.3 | element 4, asphere |
| 10 | -17.498 | 0.3 | air | asphere |
| 11 | -10.357 | 1 | 1.69895 / 30.1 | element 5 |
| 12 | 4.46 | 0.2 | air |  |
| 13 | 8.349 | 2 | 1.6968 / 55.5 | element 6 |
| 14 | -16.887 | d14 | air |  |
| 15 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.00521824 | 1.85904E-05 | 4.48315E-04 | -1.56662E-04 | 2.29432E-05 |
| 10 | 4.61553 | 1.88617E-03 | 1.71106E-05 | 2.50225E-05 | 5.38693E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.87 | mm | 0.0355 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 10.36 | mm | 0.0414 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
