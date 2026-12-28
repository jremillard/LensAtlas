# Zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05

- lens: US8456751B2/table-2
- source: US8456751B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.6 to 15.01
- f_number: 4.05
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system having fisheye zoom lens and
optical apparatus having the optical system". It has 12 elements and one aspheric surface. The focal
length is 8.6 to 15.01 mm at f/4.05, with a half field of 87.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d23 |
|---|---|---|---|---|---|
| 1 | 8.6 | 4.05 | 87.5 | 13.19 | 39.99 |
| 2 | 11.44 | 4.05 | 87.5 | 6.74 | 47.23 |
| 3 | 15.01 | 4.05 | 87.5 | 2.09 | 56.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.6 | 1.804 / 46.6 | element 1 |
| 2 | 18.1 | 15.41 | air |  |
| 3 | 38.618 | 1.8 | 1.804 / 46.6 | element 2 |
| 4 | 14.968 | 5.55 | air |  |
| 5 | -38.773 | 1.36 | 1.497 / 81.5 | element 3 |
| 6 | 13.721 | 7 | 1.8061 / 33.3 | element 4 |
| 7 | -41.538 | 1.68 | air |  |
| 8 | -21.935 | 1.32 | 1.883 / 40.8 | element 5 |
| 9 | 1151.046 | d9 | air |  |
| 10 | infinity | 0.3 | air |  |
| 11 | 20.995 | 2 | 1.6727 / 32.1 | element 6 |
| 12 | -147.709 | 1 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | -32.712 | 0.93 | 1.883 / 40.8 | element 7 |
| 15 | 12.947 | 3.12 | 1.5927 / 35.3 | element 8 |
| 16 | -71.723 | 0.28 | air |  |
| 17 | 31.397 | 4.6 | 1.48749 / 70.2 | element 9 |
| 18 | -10.807 | 1.18 | 1.8061 / 33.3 | element 10 |
| 19 | -120.666 | 0.22 | air |  |
| 20 | 103.273 | 5.01 | 1.497 / 81.5 | element 11 |
| 21 | -14.923 | 0.33 | air |  |
| 22 | 86.516 | 2.46 | 1.58313 / 59.4 | element 12, asphere |
| 23 | -49.317 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -1.79213E-05 | -2.20392E-08 | 4.39447E-12 | -4.83129E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.99 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 87.5 deg, position 1 | 12 | mm | 0.24 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.44 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.23 | mm | 0.189 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 87.5 deg, position 2 | 15.98 | mm | 0.32 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.01 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.34 | mm | 0.225 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 87.5 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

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
