# Zoom lens, 10 elements, 1.88 to 7.5 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-3
- source: US9715092B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.88 to 7.5
- f_number: 1.6 to 3.5
- half_field_deg: 81.05 to 30.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.88 to 7.5 mm
at f/1.6 to 3.5, with a half field of 81.05 to 30.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.88 | 1.6 | 81.05 | 19.35 | 1.5 | 1.53 |
| 2 | 3.09 | 1.99 | 80.99 | 9.68 | 3.51 | 2.55 |
| 3 | 7.5 | 3.5 | 30.71 | 1.5 | 7.12 | 10.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.154 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 11.089 | 3.12 | air |  |
| 3 | 25.416 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 6.505 | 8.22 | air |  |
| 5 | -15.443 | 0.4 | 1.72916 / 54.7 | element 3 |
| 6 | 17.588 | 0.15 | air |  |
| 7 | 15.031 | 1.41 | 1.95906 / 17.5 | element 4 |
| 8 | 74.562 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.626 | 5.81 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -34.115 | 1.57 | air | asphere |
| 12 | 49.436 | 0.4 | 1.84666 / 23.8 | element 6 |
| 13 | 9.584 | 2.49 | 1.497 / 81.5 | element 7 |
| 14 | -13.77 | 0.15 | air |  |
| 15 | -269.774 | 1.08 | 1.497 / 81.5 | element 8 |
| 16 | -17.814 | d16 | air |  |
| 17 | -48.004 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | 53.579 | d18 | air |  |
| 19 | 16.426 | 1.95 | 1.497 / 81.5 | element 10 |
| 20 | -29.481 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.60393 | -6.92722E-05 | -1.14491E-06 | 6.40109E-08 | -1.62662E-09 |
| 11 | 0 | 2.14069E-04 | -1.41998E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.88 | mm | 0.00752 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 81.05 deg, position 1 | 2.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 3.09 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 80.99 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 7.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.71 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
