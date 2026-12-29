# Zoom lens, 6 elements, 7.05 to 19.74 mm, f/3.51 to 5.62

- lens: US6351337B1/embodiment-1
- source: US6351337B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.05 to 19.74
- f_number: 3.51 to 5.62
- half_field_deg: 31.45 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 7.05 to 19.74 mm at f/3.51 to 5.62, with a
half field of 31.45 to 11.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 7.05 | 3.51 | 31.45 | 16.19 | 3.69 | 2 | 1.678802 |
| 2 | 19.74 | 5.62 | 11.6 | 2.09 | 1.62 | 15.05 | -0.408814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.16 | 1.94 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 5.998 | 2.17 | air |  |
| 3 | 8.078 | 2.26 | 1.84665 / 23.8 | element 2 |
| 4 | 12.316 | d4 | air |  |
| 5 | infinity | 1.02 | air | stop |
| 6 | 7.333 | 2.2 | 1.5938 / 61.4 | element 3, asphere |
| 7 | -40.541 | 0.84 | air |  |
| 8 | 13.712 | 1.87 | 1.5938 / 61.4 | element 4, asphere |
| 9 | -19.337 | 1.35 | air | asphere |
| 10 | -60.842 | 1.1 | 1.84665 / 23.8 | element 5 |
| 11 | 5.191 | d11 | air |  |
| 12 | 11.664 | 2.07 | 1.69894 / 30.1 | element 6 |
| 13 | 202.093 | d13 | air |  |
| 14 | infinity | 3 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.09085 | 9.23161E-05 | 5.13572E-07 | 1.54307E-09 | 5.23467E-11 |
| 6 | -1.03466 | 1.14157E-04 | -4.40343E-06 | -1.50076E-08 | -9.51419E-11 |
| 8 | -0.37537 | -5.94183E-04 | -1.53468E-06 | -9.71282E-09 | -5.45055E-11 |
| 9 | -2.01293 | -2.167E-04 | 1.29716E-06 | 5.4675E-09 | -7.27697E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.05 | mm | 0.0282 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 19.74 | mm | 0.079 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
