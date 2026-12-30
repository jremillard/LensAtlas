# Zoom lens, 7 elements, 6.31 to 10.56 mm, f/3.55 to 4.53

- lens: US7619832B2/example-1
- source: US7619832B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.31 to 10.56
- f_number: 3.55 to 4.53
- half_field_deg: 29.35 to 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 7 elements and 2
aspheric surfaces. The focal length is 6.31 to 10.56 mm at f/3.55 to 4.53, with a half field of
29.35 to 18.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.31 | 3.55 | 29.35 | 8.34 | 5 | 0.530116 |
| 2 | 8.97 | not given | not given | 2.94 | 6.85 | 0.526121 |
| 3 | 10.56 | 4.53 | 18.6 | 1 | 7.95 | 0.53318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.345 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 8.327 | 3.41 | air |  |
| 3 | infinity | 12 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.72 | air |  |
| 5 | -13.225 | 1.5 | 1.84666 / 23.9 | element 2 |
| 6 | -11.139 | 0.7 | 1.48749 / 70.2 | element 3 |
| 7 | 225.227 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 4.545 | 2.2 | 1.7432 / 49.3 | element 4, asphere |
| 10 | -12.519 | 0.3 | air | asphere |
| 11 | -10.045 | 1 | 1.69895 / 30.1 | element 5 |
| 12 | 4.176 | 0.2 | air |  |
| 13 | 7.146 | 2 | 1.6968 / 55.5 | element 6 |
| 14 | 131.113 | d14 | air |  |
| 15 | 11.679 | 1.5 | 1.48749 / 70.2 | element 7 |
| 16 | 27.893 | 1 | air |  |
| 17 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.0664966 | 1.74069E-04 | 4.67119E-04 | -1.47826E-04 | 2.16085E-05 |
| 10 | 4.27738 | 2.59427E-03 | 1.36497E-04 | -1.57732E-05 | 1.27714E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.31 | mm | 0.0252 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.97 | mm | 0.0359 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10.56 | mm | 0.0422 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
