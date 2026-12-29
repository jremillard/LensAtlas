# Zoom lens, 8 elements, 39.308 to 154.332 mm, f/4.65 to 12.85

- lens: US6519095B1/example-6
- source: US6519095B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.308 to 154.332
- f_number: 4.65 to 12.85
- half_field_deg: 27.9 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 39.308 to 154.332 mm at f/4.65 to 12.85, with a half field of
27.9 to 7.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.308 | 4.646 | 27.9 | 2.054 | 14.04 | 6.95327 |
| 2 | 72.583 | 7.136 | 16.2 | 9.748 | 6.858 | 25.05133 |
| 3 | 154.332 | 12.845 | 7.9 | 15.452 | 1.25 | 68.238165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.902 | 4.756 | 1.497 / 81.54 | element 1 |
| 2 | -61.567 | 0.1 | air |  |
| 3 | -74.526 | 1.15 | 1.8044 / 39.59 | element 2 |
| 4 | 102.058 | d4 | air |  |
| 5 | -18.996 | 1 | 1.79952 / 42.22 | element 3 |
| 6 | 32.63 | 0.2 | air |  |
| 7 | 40.945 | 1.5 | 1.68893 / 31.07 | element 4 |
| 8 | -38.149 | 3.208 | air | asphere |
| 9 | 74.33 | 2.07 | 1.48749 / 70.23 | element 5 |
| 10 | -11.493 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -119.696 | 1 | 1.7725 / 49.6 | element 6 |
| 13 | 246.351 | 0.481 | air |  |
| 14 | -64.344 | 2.78 | 1.78472 / 25.68 | element 7, asphere |
| 15 | -30.758 | 3.985 | air |  |
| 16 | -10.526 | 1.12 | 1.741 / 52.64 | element 8, asphere |
| 17 | -51.031 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.0606E-04 | 1.1505E-06 | -1.781E-08 | 7.3914E-10 |
| 14 | 0 | 2.5936E-05 | 6.1143E-07 | -6.8854E-09 | 5.808E-11 |
| 16 | 0 | 4.8128E-05 | 1.2246E-09 | 8.1812E-10 | 2.2243E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.308 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.951 | mm | 0.0278 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 72.583 | mm | 0.29 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.048 | mm | 0.1 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 154.332 | mm | 0.617 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.231 | mm | 0.273 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
