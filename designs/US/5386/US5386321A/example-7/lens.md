# Zoom lens, 5 elements, 39.3 to 86.9 mm, f/3.6 to 8

- lens: US5386321A/example-7
- source: US5386321A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.9
- f_number: 3.6 to 8
- half_field_deg: 28.8 to 13.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 3
aspheric surfaces. The focal length is 39.3 to 86.9 mm at f/3.6 to 8, with a half field of 28.8 to
13.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.8 | 16.9245 | 6.718712 |
| 2 | 58.4 | 5.4 | 20.3 | 8.5875 | 25.201132 |
| 3 | 86.9 | 8 | 13.95 | 2.9994 | 52.64481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5411 | 2 | 1.49216 / 57.5 | element 1 |
| 2 | 28.4602 | 6.028 | air | asphere |
| 3 | 32.3365 | 1.6 | 1.69895 / 30.12 | element 2 |
| 4 | 17.8136 | 1.723 | air |  |
| 5 | 25.8956 | 7.277 | 1.4645 / 65.94 | element 3 |
| 6 | -14.7867 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -45.0078 | 2.999 | 1.49216 / 57.5 | element 4, asphere |
| 9 | -28.5755 | 6.343 | air | asphere |
| 10 | -11.9582 | 1 | 1.51728 / 69.56 | element 5 |
| 11 | -151.5315 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.2288 | 2.5309E-05 | 3.2346E-07 | -2.2486E-09 | 2.9186E-11 |
| 8 | 0 | 1.968E-05 | 3.9318E-07 | -3.1302E-09 | 0 |
| 9 | -0.003 | -1.7618E-05 | 3.1893E-07 | -5.4907E-09 | 1.2852E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 58.4 | mm | 0.234 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 86.9 | mm | 0.348 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
