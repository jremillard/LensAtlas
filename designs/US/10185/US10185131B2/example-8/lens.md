# Zoom lens, 8 elements, 12.85 to 49.07 mm, f/3.63 to 6.5

- lens: US10185131B2/example-8
- source: US10185131B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.85 to 49.07
- f_number: 3.63 to 6.5
- half_field_deg: 44.47 to 12.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 12.85 to
49.07 mm at f/3.63 to 6.5, with a half field of 44.47 to 12.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 12.85 | 3.63 | 44.47 | 15.59 | 5.74 | 1.77 |
| 2 | 26.16 | 5 | 23.415 | 5.74 | 2.59 | 14.26 |
| 3 | 49.07 | 6.5 | 12.67 | 0.7 | 0.88 | 33.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.05 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 12.212 | 2.4 | air |  |
| 3 | 16.695 | 0.9 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 12.542 | 0.3 | air | asphere |
| 5 | 13.485 | 3.37 | 1.84666 / 23.78 | element 3 |
| 6 | 29.029 | d6 | air |  |
| 7 | 10.343 | 3.57 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -32.075 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | -23.131 | 0.75 | 1.90366 / 31.32 | element 5 |
| 11 | 9.543 | 3.44 | 1.497 / 81.61 | element 6 |
| 12 | -8.787 | d12 | air | asphere |
| 13 | -18.853 | 4.51 | 1.63493 / 23.9 | element 7 |
| 14 | -10 | 2.5 | air | asphere |
| 15 | -7.428 | 1 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -779.506 | d16 | air | asphere |
| 17 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.06144E-04 | 2.45708E-06 |
| 4 | 0 | -3.38458E-04 | 2.53398E-06 |
| 7 | 0 | -4.80378E-05 | -5.64884E-07 |
| 8 | 0.225 | 1.43751E-04 | -2.86304E-07 |
| 12 | 0 | 1.03622E-04 | 9.15213E-07 |
| 14 | 0 | 1.34838E-04 | 4.46037E-08 |
| 15 | 0 | 2.61427E-04 | 2.38873E-07 |
| 16 | 0 | -8.80804E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.85 | mm | 0.0514 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.47 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 26.16 | mm | 0.105 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 49.07 | mm | 0.196 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
