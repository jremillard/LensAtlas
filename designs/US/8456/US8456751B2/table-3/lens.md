# Zoom lens, 14 elements, 8.05 to 15.07 mm, f/4.12

- lens: US8456751B2/table-3
- source: US8456751B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.05 to 15.07
- f_number: 4.12
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system having fisheye zoom lens and
optical apparatus having the optical system". It has 14 elements and one aspheric surface. The focal
length is 8.05 to 15.07 mm at f/4.12, with a half field of 87.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d25 | d27 |
|---|---|---|---|---|---|---|
| 1 | 8.05 | 4.12 | 87.5 | 20.21 | 0.19 | 40.25 |
| 2 | 11.84 | 4.12 | 87.5 | 8.6 | 2.37 | 47.75 |
| 3 | 15.07 | 4.12 | 87.5 | 3.3 | 4.25 | 54.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 2.5 | 1.804 / 46.6 | element 1 |
| 2 | 17.284 | 14.71 | air |  |
| 3 | 147.251 | 1.61 | 1.59282 / 68.6 | element 2 |
| 4 | 21.509 | 6.37 | air |  |
| 5 | -88.56 | 1.36 | 1.59282 / 68.6 | element 3 |
| 6 | 31.212 | 0.15 | air |  |
| 7 | 22.742 | 7.41 | 1.80518 / 25.4 | element 4 |
| 8 | -99.973 | 5.82 | air |  |
| 9 | -31.998 | 1.2 | 1.85135 / 40.1 | element 5, asphere |
| 10 | -900 | d10 | air |  |
| 11 | infinity | 1.46 | air |  |
| 12 | 45.129 | 1.59 | 1.883 / 40.8 | element 6 |
| 13 | -92.908 | 1.85 | air |  |
| 14 | infinity | 1.7 | air | stop |
| 15 | -18.989 | 0.75 | 1.883 / 40.8 | element 7 |
| 16 | 31.482 | 3.6 | 1.51823 / 58.9 | element 8 |
| 17 | -19.695 | 0.2 | air |  |
| 18 | 205.131 | 4.29 | 1.48749 / 70.2 | element 9 |
| 19 | -12.187 | 0.8 | 1.883 / 40.8 | element 10 |
| 20 | -26.863 | 0.2 | air |  |
| 21 | 490.055 | 3.3 | 1.5927 / 35.3 | element 11 |
| 22 | -21.668 | 0.35 | air |  |
| 23 | infinity | 0.93 | 1.834 / 37.2 | element 12 |
| 24 | 28.2 | 4.77 | 1.497 / 81.5 | element 13 |
| 25 | -31.469 | d25 | air |  |
| 26 | infinity | 1.49 | 1.48749 / 70.2 | element 14 |
| 27 | -111.396 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -4.97134E-06 | -6.72678E-09 | -4.90505E-10 | 9.41652E-12 | -5.79006E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.25 | mm | 0.161 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 87.5 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.84 | mm | 0.0474 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.75 | mm | 0.191 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 87.5 deg, position 2 | 16.77 | mm | 0.335 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 15.07 | mm | 0.0603 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.25 | mm | 0.217 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 87.5 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): no ray gets through at this field.
