# Zoom lens, 7 elements, 3 to 8.6 mm, f/2.3 to 4.1

- lens: US6721106B2/example-6
- source: US6721106B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 8.6
- f_number: 2.3 to 4.1
- half_field_deg: 38.35 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 7 elements and 4
aspheric surfaces. The focal length is 3 to 8.6 mm at f/2.3 to 4.1, with a half field of 38.35 to
14.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 2.3 | 38.35 | 2.654 | 9.631 | 2.573 | 1.200894 |
| 2 | 5.2 | 3.18 | 23.1 | 5.66 | 2.374 | 6.824 | 1.201647 |
| 3 | 8.6 | 4.1 | 14.1 | 2.654 | 1 | 11.205 | 1.201721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.376 | 0.75 | 1.7545 / 51.57 | element 1 |
| 2 | 5.908 | d2 | air |  |
| 3 | -38.428 | 0.75 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 3.454 | 1.298 | air | asphere |
| 5 | 6.786 | 2.177 | 1.5834 / 30.23 | element 3 |
| 6 | -250.47 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 4.468 | 4.23 | 1.76822 / 46.58 | element 4 |
| 9 | -5.283 | 0.01 | 1.514 / 42.83 | element 5 |
| 10 | -5.283 | 0.75 | 1.84666 / 23.82 | element 6 |
| 11 | 12.622 | d11 | air | asphere |
| 12 | -17.607 | 1.478 | 1.5251 / 56.38 | element 7 |
| 13 | -5.316 | 0.5 | air | asphere |
| 14 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.2743E-04 | 8.1018E-05 | -1.1992E-05 |
| 4 | 0 | -3.4914E-03 | -1.2871E-04 | -9.9555E-06 |
| 11 | 0 | 4.7689E-03 | 1.8896E-04 | 7.752E-05 |
| 13 | 0 | 2.6471E-03 | -5.1516E-05 | 1.8942E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 5.2 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 8.6 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
