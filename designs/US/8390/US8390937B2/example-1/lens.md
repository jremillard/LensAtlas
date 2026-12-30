# Zoom lens, 9 elements, 6.489 to 30.583 mm, f/3.01 to 5.35

- lens: US8390937B2/example-1
- source: US8390937B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.489 to 30.583
- f_number: 3.01 to 5.35
- half_field_deg: 31.8 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus and method for
manufacturing zoom lens". It has 9 elements and 3 aspheric surfaces. The focal length is 6.489 to
30.583 mm at f/3.01 to 5.35, with a half field of 31.8 to 6.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.489 | 3.01 | 31.8 | 1.38393 | 15.77947 | 4.55368 | 4.31104 | 1.069671 |
| 2 | 14.08743 | 3.65 | 14.7 | 7.18641 | 7.31912 | 7.45583 | 5.69762 | 1.05678 |
| 3 | 30.58339 | 5.35 | 6.8 | 10.16713 | 2.35477 | 18.92418 | 4.3165 | 1.031579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5627 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 14.1701 | 3.9 | 1.64 / 60.21 | element 2 |
| 3 | 127.4165 | d3 | air |  |
| 4 | 47.1921 | 1 | 1.8061 / 40.88 | element 3 |
| 5 | 6.0091 | 2.7 | air | asphere |
| 6 | -23.5464 | 0.8 | 1.754998 / 52.32 | element 4 |
| 7 | 15.3863 | 0.2 | air |  |
| 8 | 11.089 | 2 | 1.808095 / 22.76 | element 5 |
| 9 | 478.8128 | d9 | air |  |
| 10 | infinity | 1.15 | air |  |
| 11 | 8.474 | 2.3 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -20.3873 | 0.2 | air |  |
| 13 | 9.4093 | 2 | 1.804 / 46.57 | element 7 |
| 14 | -38.229 | 0.8 | 1.72825 / 28.46 | element 8 |
| 15 | 5.0271 | 1 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 15.5789 | 1.7 | 1.51473 / 63.86 | element 9, asphere |
| 18 | -81.1912 | d18 | air |  |
| 19 | infinity | 1.053 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.8796 | 4.7998E-04 | 1.712E-05 | -2.9455E-07 | 1.7916E-08 |
| 11 | -1.9399 | -1.2447E-07 | 1.1148E-05 | -1.7135E-06 | 8.2559E-08 |
| 17 | -1.8261 | -7.7954E-05 | 5.3131E-06 | -2.8052E-07 | 4.6362E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.489 | mm | 0.026 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.06984 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.08743 | mm | 0.0563 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.05699 | mm | 0.00704 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 30.58339 | mm | 0.122 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.03191 | mm | 0.0153 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
