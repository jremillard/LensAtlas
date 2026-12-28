# Zoom lens, 9 elements, 6.25 to 58.99 mm, f/2.61 to 4.44

- lens: US8102605B2/example-4
- source: US8102605B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 58.99
- f_number: 2.61 to 4.44
- half_field_deg: 29.75 to 3.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 6.25 to 58.99 mm
at f/2.61 to 4.44, with a half field of 29.75 to 3.46 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.25 | 2.61 | 29.75 | 0.15 | 12.11 | 6.59 | 1.43 | 9.11 |
| 2 | 20.35 | 3.38 | 9.95 | 10.26 | 2.75 | 2.4 | 6.71 | 13.71 |
| 3 | 58.99 | 4.44 | 3.46 | 19.9 | 1.17 | 0.55 | 20.61 | 7.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.539 | 0.93 | 1.945 / 17 | element 1, asphere |
| 2 | 20.112 | 4.6 | 1.713 / 53.9 | element 2 |
| 3 | 762.482 | 2.8 | air |  |
| 4 | 70.168 | d4 | air |  |
| 5 | -1289.834 | 0.8 | 1.883 / 40.8 | element 3 |
| 6 | 7.383 | 3.05 | air |  |
| 7 | -61.871 | 0.7 | 1.60311 / 60.6 | element 4 |
| 8 | 13.63 | 0.5 | air |  |
| 9 | 11.219 | 1.6 | 1.92286 / 18.9 | element 5 |
| 10 | 28.193 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.564 | 3 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -29.086 | 2.05 | air |  |
| 14 | 18.675 | 0.7 | 1.92286 / 18.9 | element 7 |
| 15 | 8.227 | 1.2 | air |  |
| 16 | -22.646 | 1.8 | 1.7725 / 49.6 | element 8 |
| 17 | -13.233 | 0.13 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 11.714 | 2.9 | 1.48749 / 70.2 | element 9 |
| 20 | -934.94 | d20 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0670164 | -1.70749E-06 | -1.06262E-08 | -6.47799E-11 | 5.68373E-13 | 0 |
| 12 | -0.778289 | -1.57665E-04 | 1.34233E-06 | 6.78631E-08 | -2.39089E-08 | 1.09413E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.09 | mm | 0.0404 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.75 deg, position 1 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.35 | mm | 0.0814 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.69 | mm | 0.0588 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.95 deg, position 2 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 58.99 | mm | 0.236 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.42 | mm | 0.0337 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.46 deg, position 3 | 3.57 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.25121), `ih_2` (calculated 3.49629): the printed height
  is that without distortion.
