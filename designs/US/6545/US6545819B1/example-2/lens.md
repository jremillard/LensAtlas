# Zoom lens, 8 elements, 1 to 2.54 mm, f/2.89 to 4.6

- lens: US6545819B1/example-2
- source: US6545819B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.54
- f_number: 2.89 to 4.6
- half_field_deg: 35.1 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 1 to 2.54 mm at f/2.89 to 4.6,
with a half field of 35.1 to 14 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.89 | 35.1 | 2.04 | 1.69 | 0.26 | 0.044203 |
| 2 | 1.76 | not given | not given | 0.77 | 2.69 | 0.21 | 0.044019 |
| 3 | 2.54 | 4.6 | 14 | 0.25 | 3.68 | 0.16 | 0.059727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.492 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 1.121 | 0.3 | air | asphere |
| 3 | -7.375 | 0.13 | 1.72 / 43.7 | element 2 |
| 4 | 3.048 | 0.19 | air |  |
| 5 | 2.496 | 0.27 | 1.84666 / 23.8 | element 3 |
| 6 | 13.429 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 1.142 | 0.32 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -21.428 | 0.03 | air |  |
| 10 | -3.947 | 0.22 | 1.517417 / 52.4 | element 5 |
| 11 | 1.061 | 0.08 | air |  |
| 12 | 2.86 | 0.08 | 1.84666 / 23.8 | element 6 |
| 13 | 1.004 | 0.32 | 1.772499 / 49.6 | element 7 |
| 14 | -2.683 | d14 | air |  |
| 15 | 2.498 | 0.29 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -31.782 | d16 | air |  |
| 17 | infinity | 0.43 | 1.54427 / 70.6 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.92457E-02 | 1.76441E-02 | -1.7921E-01 | 3.23743E-01 | -2.57814E-01 |
| 8 | 0 | -4.52188E-02 | -7.37087E-03 | 0 | 0 | 0 |
| 15 | 0 | -1.06457E-01 | 2.32651E-01 | -1.16441E+00 | 2.17741E+00 | -1.56135E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.76 | mm | 0.00704 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 2.54 | mm | 0.0102 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
