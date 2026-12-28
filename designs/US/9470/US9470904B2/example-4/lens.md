# Zoom lens, 11 elements, 5.13 to 77.6 mm, f/3.58 to 6.07

- lens: US9470904B2/example-4
- source: US9470904B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 77.6
- f_number: 3.58 to 6.07
- half_field_deg: 37.82 to 2.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to 77.6 mm
at f/3.58 to 6.07, with a half field of 37.82 to 2.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.58 | 37.82 | 0.7 | 22.68 | 6.4 | 5.8 |
| 2 | 18.81 | 4.72 | 11.66 | 14.39 | 6.6 | 4.99 | 14.08 |
| 3 | 77.6 | 6.07 | 2.83 | 29.25 | 1.39 | 22.14 | 6.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.452 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 28.34 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 210.84 | 0.2 | air |  |
| 4 | 30.299 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 124.282 | d5 | air |  |
| 6 | 132.715 | 0.65 | 1.804 / 46.6 | element 4 |
| 7 | 6.602 | 3.75 | air |  |
| 8 | -17.644 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 53.704 | 0.2 | air |  |
| 10 | 15.107 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 45.209 | d11 | air |  |
| 12 | infinity | 0.46 | air | stop |
| 13 | 5.519 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -24.286 | 0.6 | air | asphere |
| 15 | 14.548 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 4.81 | 0.46 | air |  |
| 17 | 7.779 | 1.4 | 1.48749 / 70.2 | element 9 |
| 18 | 17.634 | d18 | air |  |
| 19 | 18.2 | 1.85 | 1.7725 / 49.6 | element 10 |
| 20 | -37.698 | 0.5 | 1.80518 / 25.4 | element 11 |
| 21 | 108.654 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.0281482 | -5.11671E-04 | -1.41521E-05 | 2.90395E-07 | -4.05939E-08 |
| 14 | -10.8553 | 8.96729E-05 | -3.50338E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.46 | mm | 0.0298 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.82 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.81 | mm | 0.0752 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.74 | mm | 0.063 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.66 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.27 | mm | 0.0388 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.83 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
