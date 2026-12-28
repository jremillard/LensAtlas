# Zoom lens, 13 elements, 3.6 to 340 mm, f/3.5 to 9

- lens: US8792047B2/example-7
- source: US8792047B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 340
- f_number: 3.5 to 9
- half_field_deg: 42.12 to 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 3.6 to 340 mm
at f/3.5 to 9, with a half field of 42.12 to 0.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 3.5 | 42.12 | 0.5 | 29.12 | 17.55 | 2.28 | 2.85 | 9.65 |
| 2 | 14.51 | 5 | 14.95 | 20.5 | 9.42 | 2.6 | 2.57 | 7.32 | 21.03 |
| 3 | 340 | 9 | 0.65 | 79.15 | 1.17 | 0 | 11.94 | 37.74 | 1.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.42 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 49.37 | 6.95 | 1.59282 / 68.6 | element 2 |
| 3 | -1197.279 | 0.18 | air |  |
| 4 | 46.135 | 4.25 | 1.43875 / 94.9 | element 3 |
| 5 | 219.343 | d5 | air |  |
| 6 | 3857.846 | 0.5 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.384 | 5.38 | air | asphere |
| 8 | -37.53 | 0.5 | 1.7725 / 49.6 | element 5 |
| 9 | 26.886 | 0.2 | air |  |
| 10 | 18.126 | 2 | 2.00178 / 19.3 | element 6 |
| 11 | 104.14 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.094 | 3 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -75.681 | 1.46 | air | asphere |
| 15 | 26.802 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 10.724 | 0.37 | air |  |
| 17 | 13.612 | 0.5 | 1.7432 / 49.3 | element 9 |
| 18 | 7.503 | 3.45 | 1.456 / 90.3 | element 10 |
| 19 | -36.264 | d19 | air | asphere |
| 20 | 51.283 | 0.5 | 1.51633 / 64.1 | element 11 |
| 21 | 16.483 | d21 | air |  |
| 22 | 24.725 | 2.4 | 1.7859 / 44.2 | element 12 |
| 23 | -29.675 | 0.5 | 1.92286 / 18.9 | element 13 |
| 24 | -86.407 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 92734.2 | 3.81002E-05 | -3.08623E-07 | 9.42749E-10 | 0 |
| 7 | -0.101331 | 2.19036E-05 | 1.40543E-06 | -2.72919E-08 | 0 |
| 13 | -0.0851411 | -1.17522E-04 | -1.30376E-07 | -2.15967E-08 | 2.62605E-10 |
| 14 | -34.9998 | -2.57554E-05 | -4.66479E-07 | 0 | 0 |
| 19 | -1.12299 | 1.68053E-06 | 6.56435E-07 | 1.63883E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.48 | mm | 0.0419 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.12 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14.51 | mm | 0.058 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.86 | mm | 0.0874 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.95 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 340 | mm | 1.36 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.28 | mm | 0.17 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.69266): the printed height is that without distortion.
