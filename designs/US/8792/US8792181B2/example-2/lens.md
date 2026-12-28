# Zoom lens, 12 elements, 4.64 to 135 mm, f/3.61 to 10

- lens: US8792181B2/example-2
- source: US8792181B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 135
- f_number: 3.61 to 10
- half_field_deg: 35.72 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.64 to 135 mm
at f/3.61 to 10, with a half field of 35.72 to 1.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 3.61 | 35.72 | 0.73 | 17.71 | 1.15 | 1.64 | 7.37 |
| 2 | 26.13 | 5.73 | 8.43 | 16.38 | 4.35 | 5.39 | 4.04 | 14.87 |
| 3 | 135 | 10 | 1.64 | 26.06 | 0.45 | 9.57 | 23.55 | 0.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.396 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 24.872 | 3 | 1.497 / 81.5 | element 2 |
| 3 | 529.769 | 0.1 | air |  |
| 4 | 28.044 | 2.2 | 1.713 / 53.9 | element 3 |
| 5 | 137.149 | d5 | air |  |
| 6 | 2506.984 | 0.42 | 1.883 / 40.8 | element 4 |
| 7 | 5.554 | 2.9 | air |  |
| 8 | -19.557 | 0.4 | 1.804 / 46.6 | element 5 |
| 9 | 29.885 | 0.1 | air |  |
| 10 | 11.622 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 46.749 | d11 | air |  |
| 12 | 8.696 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -21.805 | 1.65 | air | asphere |
| 14 | infinity | 0.75 | air | stop |
| 15 | 17.409 | 0.5 | 2.00069 / 25.5 | element 8 |
| 16 | 8.296 | 0.33 | air |  |
| 17 | -92.16 | 1.4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -9.683 | d18 | air | asphere |
| 19 | -124.437 | 0.4 | 1.883 / 40.8 | element 10 |
| 20 | 24.151 | d20 | air |  |
| 21 | 15.69 | 2.8 | 1.7725 / 49.6 | element 11 |
| 22 | -28.965 | 0.5 | 1.95906 / 17.5 | element 12 |
| 23 | -89.958 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.721454 | -3.04318E-04 | 3.12925E-05 | -9.52299E-07 | 5.44742E-07 |
| 13 | 0 | 4.92584E-04 | 6.28861E-05 | -4.23438E-06 | 8.80236E-07 |
| 17 | 0 | 1.64464E-03 | 1.664E-04 | -1.34793E-05 | 2.40701E-06 |
| 18 | -9.60867 | -1.37845E-04 | 1.43501E-04 | -5.45282E-06 | 1.61494E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.23 | mm | 0.0369 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.72 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 26.13 | mm | 0.105 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.73 | mm | 0.0669 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.43 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.8 | mm | 0.0675 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.64 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.90272), `ih_3` (calculated 3.97001): the printed height
  is that without distortion.
