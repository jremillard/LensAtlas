# Zoom lens, 5 elements, 6.5 to 21 mm, f/3.37 to 6.84

- lens: US7667900B2/example-3
- source: US7667900B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 21
- f_number: 3.37 to 6.84
- half_field_deg: 31.8 to 10.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 2 aspheric surfaces. The focal length is 6.5 to 21 mm at f/3.37 to
6.84, with a half field of 31.8 to 10.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.37 | 31.8 | 9.8452 | 10.35216 | 1.779691 |
| 2 | 11 | 4.44 | 19.25 | 4.18087 | 15.35216 | 1.779852 |
| 3 | 21 | 6.84 | 10.185 | 0.28477 | 26.46327 | 1.780403 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.3306 | 0.8 | 1.8061 / 40.94 | element 1 |
| 2 | 4.2371 | 1.7 | air | asphere |
| 3 | 8.5683 | 1.6 | 1.80809 / 22.76 | element 2 |
| 4 | 28.7483 | d4 | air |  |
| 5 | 5.389 | 1.8 | 1.6097 / 57.79 | element 3, asphere |
| 6 | 19.7297 | 1.2458 | air |  |
| 7 | 13.9576 | 1 | 1.84666 / 23.78 | element 4 |
| 8 | 5.4653 | 0.24 | air |  |
| 9 | 10.3653 | 2.4 | 1.618 / 63.38 | element 5 |
| 10 | -10.7596 | d10 | air |  |
| 11 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8199 | 1.755E-05 | -3.2348E-06 | -3.8391E-07 | 2.2631E-08 |
| 5 | -0.7746 | -3.0393E-06 | 1.4038E-06 | -7.3224E-08 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.77954 | mm | 0.00712 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.77954 | mm | 0.00712 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.77954 | mm | 0.0105 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
