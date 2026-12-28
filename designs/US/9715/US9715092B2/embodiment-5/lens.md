# Zoom lens, 10 elements, 1.84 to 18.37 mm, f/1.6 to 4.9

- lens: US9715092B2/embodiment-5
- source: US9715092B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.84 to 18.37
- f_number: 1.6 to 4.9
- half_field_deg: 82 to 12.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.84 to 18.37
mm at f/1.6 to 4.9, with a half field of 82 to 12.44 degrees. The table gives 3 positions.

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
| 1 | 1.84 | 1.6 | 82 | 49.61 | 1.5 | 2.12 |
| 2 | 3.07 | 1.84 | 80.99 | 28.26 | 2.38 | 4.17 |
| 3 | 18.37 | 4.9 | 12.44 | 1.5 | 8.32 | 28.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.696 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 13.243 | 4.05 | air |  |
| 3 | 24.861 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 9.367 | 8.71 | air |  |
| 5 | -24.039 | 0.65 | 1.6968 / 55.5 | element 3 |
| 6 | 30.885 | 0.15 | air |  |
| 7 | 21.828 | 1.94 | 1.95906 / 17.5 | element 4 |
| 8 | 80.313 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 10.84 | 5.97 | 1.6935 / 53.2 | element 5, asphere |
| 11 | 23.629 | 2.02 | air | asphere |
| 12 | 22.054 | 0.4 | 1.85478 / 24.8 | element 6 |
| 13 | 9.602 | 4.23 | 1.497 / 81.5 | element 7 |
| 14 | -14.229 | 0.15 | air |  |
| 15 | 14.108 | 1.54 | 1.497 / 81.5 | element 8 |
| 16 | 48.947 | d16 | air |  |
| 17 | -92.066 | 0.7 | 1.6968 / 55.5 | element 9 |
| 18 | 14.722 | d18 | air |  |
| 19 | 12.665 | 2.57 | 1.497 / 81.5 | element 10 |
| 20 | -46.851 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.0201725 | -1.22434E-05 | 1.06289E-07 | -8.40518E-09 | 7.12164E-11 |
| 11 | 0 | 2.05184E-04 | 9.17735E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.84 | mm | 0.00736 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 82 deg, position 1 | 2.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 3.07 | mm | 0.0123 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 80.99 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.37 | mm | 0.0735 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.44 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_3` (calculated 4.87418): the printed spaces give BF 4.82 as stated (2.00 +
  2.00/1.51633 + 1.50); paraxial focus of the rounded data is 4.874.
