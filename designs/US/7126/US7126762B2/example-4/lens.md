# Zoom lens, 8 elements, 6.34 to 36.82 mm, f/2.9 to 5.06

- lens: US7126762B2/example-4
- source: US7126762B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.34 to 36.82
- f_number: 2.9 to 5.06
- half_field_deg: 30.6 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device, and camera". It has 8 elements and 3 aspheric surfaces. The focal length is 6.34 to 36.82 mm
at f/2.9 to 5.06, with a half field of 30.6 to 5.5 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.34 | 2.9 | 30.6 | 0.7 | 19.585 | 3.996 | 6.817 | 1.115216 |
| 2 | 15.5 | 3.45 | 13 | 10.671 | 7.511 | 8.293 | 7.479 | 1.124847 |
| 3 | 36.82 | 5.06 | 5.5 | 16.178 | 1.3 | 22.12 | 4.348 | 1.158305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.16 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 18.4 | 2.7 | 1.7725 / 49.65 | element 2 |
| 3 | 140.1 | d3 | air |  |
| 4 | 40.693 | 1 | 1.834 / 37.35 | element 3 |
| 5 | 8.018 | 3.25 | air |  |
| 6 | -65.381 | 1.2 | 1.60602 / 57.44 | element 4, asphere |
| 7 | 8.532 | 0.8 | air | asphere |
| 8 | 11.854 | 2 | 1.80518 / 25.46 | element 5 |
| 9 | -1327.469 | d9 | air |  |
| 10 | infinity | 0.9 | air | stop |
| 11 | 4.669 | 2.035 | 1.66547 / 55.18 | element 6, asphere |
| 12 | 486.933 | 0.2 | air |  |
| 13 | 7.866 | 0.6 | 1.84666 / 23.78 | element 7 |
| 14 | 3.673 | d14 | air |  |
| 15 | 12.91 | 1.935 | 1.7433 / 49.23 | element 8 |
| 16 | 134.32 | d16 | air |  |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.07977E-04 | 2.25294E-05 | -4.18253E-07 | 3.40728E-09 |
| 7 | 0 | -7.82394E-04 | 2.50059E-05 | -5.2051E-07 | 4.17755E-09 |
| 11 | 0 | -7.40167E-04 | -2.50692E-05 | -5.46704E-07 | -5.52918E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 36.82 | mm | 0.147 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
