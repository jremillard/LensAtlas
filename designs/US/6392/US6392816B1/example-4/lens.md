# Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.25

- lens: US6392816B1/example-4
- source: US6392816B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.63
- f_number: 2.88 to 3.25
- half_field_deg: 29.25 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system and
optical apparatus having the same". It has 15 elements and 2 aspheric surfaces. The focal length is
1 to 9.63 mm at f/2.88 to 3.25, with a half field of 29.25 to 3.35 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 29.25 | 0.13 | 4.71 | 0.38 | 1.83 | 0.852419 |
| 2 | 5.16 | not given | not given | 3.62 | 1.22 | 1.59 | 0.61 | 0.868231 |
| 3 | 9.63 | 3.25 | 3.35 | 4.61 | 0.24 | 1.09 | 1.28 | 0.693988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.842 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 5.523 | 0.87 | 1.496999 / 81.5 | element 2 |
| 3 | -69.186 | 0.03 | air |  |
| 4 | 4.752 | 0.52 | 1.696797 / 55.5 | element 3 |
| 5 | 11.378 | d5 | air |  |
| 6 | 6.178 | 0.13 | 1.804 / 46.6 | element 4 |
| 7 | 1.251 | 0.8 | air |  |
| 8 | -3.897 | 0.11 | 1.696797 / 55.5 | element 5 |
| 9 | -57.209 | 0.07 | air |  |
| 10 | 2.005 | 0.48 | 1.84666 / 23.8 | element 6 |
| 11 | 24.977 | 0.1 | 1.834 / 37.2 | element 7 |
| 12 | 2.502 | d12 | air |  |
| 13 | infinity | 0.31 | air | stop |
| 14 | 8.36 | 0.29 | 1.696797 / 55.5 | element 8 |
| 15 | -5.179 | 0.11 | air |  |
| 16 | 5.216 | 0.39 | 1.603112 / 60.6 | element 9 |
| 17 | -2.212 | 0.08 | 1.84666 / 23.8 | element 10 |
| 18 | -5.71 | d18 | air |  |
| 19 | -3.16 | 0.28 | 1.688931 / 31.1 | element 11, asphere |
| 20 | -1.923 | 0.09 | 1.51633 / 64.1 | element 12 |
| 21 | 5.859 | d21 | air |  |
| 22 | 2.576 | 0.4 | 1.6935 / 53.2 | element 13 |
| 23 | -3.132 | 0.03 | air | asphere |
| 24 | 4.07 | 0.43 | 1.48749 / 70.2 | element 14 |
| 25 | -3.377 | 0.09 | 1.761821 / 26.5 | element 15 |
| 26 | 2.926 | 0.44 | air |  |
| 27 | infinity | 0.41 | 1.51633 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -2.65597 | -1.37784E-02 | 1.40206E-02 | -2.28026E-02 |
| 23 | -3.69108 | 1.20402E-02 | 1.06619E-03 | -2.07806E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.16 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 9.63 | mm | 0.0385 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 23 is printed as 3.132 and taken as -3.132. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
