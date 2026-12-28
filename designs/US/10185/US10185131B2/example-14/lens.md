# Zoom lens, 9 elements, 9.6 to 18.43 mm, f/3.63 to 5.78

- lens: US10185131B2/example-14
- source: US10185131B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.6 to 18.43
- f_number: 3.63 to 5.78
- half_field_deg: 53.39 to 31.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 9.6 to
18.43 mm at f/3.63 to 5.78, with a half field of 53.39 to 31.03 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 9.6 | 3.63 | 53.39 | 22.18 | 3.88 | 5 |
| 2 | 13.58 | 4.6 | 40.24 | 12.33 | 3.77 | 8.17 |
| 3 | 18.43 | 5.78 | 31.03 | 6.53 | 3.34 | 12.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.362 | 0.51 | 1.94595 / 17.98 | element 1 |
| 2 | 11.523 | 6.93 | air |  |
| 3 | -311.41 | 0.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 14.616 | 2.63 | air | asphere |
| 5 | 20.325 | 4 | 1.94595 / 17.98 | element 3 |
| 6 | 229.857 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 8.1 | 2.33 | 1.497 / 81.61 | element 4, asphere |
| 9 | -783.952 | 3.82 | air | asphere |
| 10 | 26.179 | 1.95 | 1.497 / 81.61 | element 5 |
| 11 | -20.083 | 0.5 | 2.00069 / 25.46 | element 6 |
| 12 | 206.331 | 1 | air |  |
| 13 | 43.679 | 4.31 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -5.929 | 0.5 | 1.8061 / 40.92 | element 8 |
| 15 | -17.567 | d15 | air |  |
| 16 | -8.2 | 0.5 | 1.497 / 81.61 | element 9 |
| 17 | -32.744 | d17 | air | asphere |
| 18 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.85747E-06 | -1.02676E-07 | 5.72335E-10 | 0 |
| 4 | 0 | -2.74806E-05 | -2.27684E-07 | 0 | 0 |
| 8 | 0 | -7.8237E-05 | -3.93359E-07 | 0 | 0 |
| 9 | 0 | 5.84011E-05 | 5.78357E-07 | 0 | 0 |
| 13 | 0 | -8.31381E-05 | -1.97851E-06 | 1.5483E-08 | -2.3742E-09 |
| 17 | 0 | 1.62502E-04 | -6.60527E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.6 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.39 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 13.58 | mm | 0.0543 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 18.43 | mm | 0.0737 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
