# Zoom lens, 10 elements, 1.1 to 5.51 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-7
- source: US9715092B2
- example: Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.1 to 5.51
- f_number: 1.6 to 3.5
- half_field_deg: 94.9 to 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.1 to 5.51 mm
at f/1.6 to 3.5, with a half field of 94.9 to 42.6 degrees. The table gives 3 positions.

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
| 1 | 1.1 | 1.6 | 94.9 | 27.47 | 1.5 | 1.52 |
| 2 | 2.82 | 2.3 | 94.97 | 7.31 | 5.97 | 3.21 |
| 3 | 5.51 | 3.5 | 42.6 | 1.5 | 7.08 | 12.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.396 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 11.101 | 4.55 | air |  |
| 3 | 41.771 | 0.75 | 1.7725 / 49.6 | element 2 |
| 4 | 6.372 | 7.37 | air |  |
| 5 | -20.443 | 0.45 | 1.6968 / 55.5 | element 3 |
| 6 | 10.652 | 0.15 | air |  |
| 7 | 10.135 | 3.17 | 1.95906 / 17.5 | element 4 |
| 8 | 29.037 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 15.418 | 5.98 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -257.173 | 1.62 | air | asphere |
| 12 | 34.506 | 0.4 | 1.84666 / 23.8 | element 6 |
| 13 | 10.648 | 2.25 | 1.497 / 81.5 | element 7 |
| 14 | -16.962 | 0.15 | air |  |
| 15 | 68.193 | 1.24 | 1.497 / 81.5 | element 8 |
| 16 | -14 | d16 | air |  |
| 17 | -37.064 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | -93.359 | d18 | air |  |
| 19 | 12.012 | 2.17 | 1.497 / 81.5 | element 10 |
| 20 | -76.369 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.436427 | -1.60904E-04 | -1.70189E-06 | 1.0308E-08 | -2.33625E-09 |
| 11 | 0 | 6.18458E-05 | -2.28778E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 2.82 | mm | 0.0113 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.81 | mm | 0.0192 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 5.51 | mm | 0.022 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.81 | mm | 0.0192 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.6 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.57 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
