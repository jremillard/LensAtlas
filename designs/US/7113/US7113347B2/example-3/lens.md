# Zoom lens, 7 elements, 1 to 2 mm, f/2.49 to 3.5

- lens: US7113347B2/example-3
- source: US7113347B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2.49 to 3.5
- half_field_deg: 35.1 to 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 3 aspheric surfaces. The focal length is 1 to 2 mm at f/2.49 to 3.5,
with a half field of 35.1 to 18.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.49 | 35.1 | 2.12 | 0.79 | 0.59 | 0.299815 |
| 2 | 1.52 | not given | not given | 0.84 | 1.45 | 0.57 | 0.299718 |
| 3 | 2 | 3.5 | 18.8 | 0.41 | 2.35 | 0.32 | 0.291898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.872 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 0.984 | 0.51 | air | asphere |
| 3 | 2.011 | 0.25 | 1.84666 / 23.8 | element 2 |
| 4 | 3.882 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 1.049 | 0.38 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -18.496 | 0.06 | air |  |
| 8 | -1.875 | 0.14 | 1.522494 / 59.8 | element 4 |
| 9 | 1.019 | 0.1 | air |  |
| 10 | 7.075 | 0.08 | 1.805181 / 25.4 | element 5 |
| 11 | 0.879 | 0.35 | 1.772499 / 49.6 | element 6 |
| 12 | -1.696 | d12 | air |  |
| 13 | 2.412 | 0.25 | 1.58313 / 59.5 | element 7, asphere |
| 14 | -39.003 | d14 | air |  |
| 15 | infinity | 0.43 | 1.54427 / 70.6 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.14032E-01 | 2.67387E-02 | -3.23821E-01 | 4.20448E-01 | -3.39683E-01 |
| 6 | 0 | -3.07051E-02 | 2.68063E-02 | 0 | 0 | 0 |
| 13 | 0 | -2.75565E-02 | 1.56521E-01 | -5.60681E-01 | 1.06327E+00 | -7.73626E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.52 | mm | 0.00608 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
