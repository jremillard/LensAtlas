# Zoom lens, 9 elements, 5.12 to 39.5 mm, f/2.95 to 6.08

- lens: US8159758B2/embodiment-1
- source: US8159758B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 39.5
- f_number: 2.95 to 6.08
- half_field_deg: 34.2 to 5.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.12 to 39.5 mm at
f/2.95 to 6.08, with a half field of 34.2 to 5.61 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.95 | 34.2 | 0.4 | 19.26 | 5.22 | 3 |
| 2 | 17.7 | 4.46 | 12.4 | 7.07 | 2.4 | 3.82 | 10.96 |
| 3 | 39.5 | 6.08 | 5.61 | 18.31 | 1 | 18.98 | 4.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.606 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 16.244 | 3.4 | 1.59282 / 68.6 | element 2 |
| 3 | 75.577 | d3 | air |  |
| 4 | 46.419 | 0.7 | 1.883 / 40.8 | element 3 |
| 5 | 6.927 | 3.23 | air |  |
| 6 | -26.009 | 0.55 | 1.84862 / 40 | element 4 |
| 7 | 25.79 | 0.23 | air | asphere |
| 8 | 12.089 | 1.4 | 2.00178 / 19.3 | element 5, asphere |
| 9 | 46.536 | d9 | air |  |
| 10 | infinity | -0.35 | air | stop |
| 11 | 7.83 | 2.1 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -16.38 | 0.2 | air | asphere |
| 13 | 4.389 | 1.4 | 1.6968 / 55.5 | element 7 |
| 14 | 8.649 | 0.5 | 2.00069 / 25.5 | element 8 |
| 15 | 3.462 | d15 | air |  |
| 16 | 16.516 | 1.75 | 1.6968 / 55.5 | element 9 |
| 17 | 143.428 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -2.21343 | -1.57161E-05 | 3.80314E-08 | -6.43111E-09 | 0 |
| 8 | 0.134269 | -1.06906E-04 | -1.67554E-06 | 4.15566E-08 | -6.2135E-10 |
| 11 | -1.40922 | -7.25682E-05 | -7.02094E-06 | 0 | 0 |
| 12 | -15.9485 | -4.18803E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.26 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.7 | mm | 0.0708 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.22 | mm | 0.0489 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 39.5 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.58 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
