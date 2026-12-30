# Zoom lens, 11 elements, 18.2 to 43.61 mm, f/3.13 to 5.76

- lens: US8547644B2/example-4
- source: US8547644B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 43.61
- f_number: 3.13 to 5.76
- half_field_deg: 34.63 to 17.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 11 elements and 4 aspheric surfaces. The focal length is 18.2 to 43.61 mm at
f/3.13 to 5.76, with a half field of 34.63 to 17.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.13 | 34.63 | 13.81 | 1.93 | 2 | 3.39 |
| 2 | 31.44 | 4.43 | 23.48 | 4.33 | 2.69 | 2 | 10.15 |
| 3 | 43.61 | 5.76 | 17.39 | 1.6 | 2.45 | 1.99 | 17.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.313 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 14.785 | 4.34 | air |  |
| 3 | 21.599 | 2.46 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 34.169 | d4 | air |  |
| 5 | 18.788 | 3.63 | 1.59201 / 67 | element 3, asphere |
| 6 | -35.901 | 0.1 | air |  |
| 7 | 23.208 | 1.93 | 1.55332 / 71.7 | element 4 |
| 8 | -90.367 | 0.8 | 1.84666 / 23.9 | element 5 |
| 9 | 96.686 | 2.19 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -29.399 | 1.4 | 1.73077 / 40.5 | element 6, asphere |
| 12 | 14.505 | 0 | air |  |
| 13 | 14.638 | 3.03 | 1.55332 / 71.7 | element 7 |
| 14 | -10.885 | d14 | air |  |
| 15 | -67.89 | 1.5 | 1.51633 / 64.2 | element 8 |
| 16 | 217.261 | d16 | air |  |
| 17 | -27.159 | 2.36 | 1.80486 / 24.7 | element 9 |
| 18 | -15 | 3.46 | air | asphere |
| 19 | -9.147 | 1.2 | 1.804 / 46.6 | element 10 |
| 20 | -109.089 | d20 | air |  |
| 21 | -88.284 | 3.2 | 1.883 / 40.8 | element 11 |
| 22 | -28.458 | 0.1 | air |  |
| 23 | infinity | 2.36 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.1 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.93995E-06 | 5.19865E-09 | -5.76208E-11 | 1.30768E-12 |
| 5 | 0 | -3.90943E-05 | 5.14878E-08 | -3.2717E-09 | 2.02039E-11 |
| 11 | 0 | -1.33975E-04 | -2.84731E-07 | -1.25955E-08 | 3.31385E-10 |
| 18 | 0 | -2.77017E-05 | -6.65061E-07 | 1.21342E-08 | -1.84742E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.57 | mm | 0.0091 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 31.44 | mm | 0.126 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 43.61 | mm | 0.174 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
