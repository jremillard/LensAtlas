# Zoom lens, 12 elements, 4.63 to 71 mm, f/3.57 to 7.92

- lens: US8792181B2/example-3
- source: US8792181B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 71
- f_number: 3.57 to 7.92
- half_field_deg: 35.72 to 3.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.63 to 71 mm
at f/3.57 to 7.92, with a half field of 35.72 to 3.12 degrees. The table gives 3 positions.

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
| 1 | 4.63 | 3.57 | 35.72 | 0.61 | 17.43 | 1.15 | 1.64 | 7.76 |
| 2 | 24.88 | 5.75 | 8.85 | 13.49 | 4.26 | 12.96 | 0.84 | 10.89 |
| 3 | 71 | 7.92 | 3.12 | 20.63 | 1.47 | 21.73 | 7.91 | 4.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.706 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 23.739 | 3 | 1.497 / 81.5 | element 2 |
| 3 | 342.471 | 0.1 | air |  |
| 4 | 26.171 | 2 | 1.713 / 53.9 | element 3 |
| 5 | 213.11 | d5 | air |  |
| 6 | 237.49 | 0.42 | 1.883 / 40.8 | element 4 |
| 7 | 5.44 | 3.2 | air |  |
| 8 | -18.921 | 0.4 | 1.804 / 46.6 | element 5 |
| 9 | 46.68 | 0.1 | air |  |
| 10 | 11.836 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 37.257 | d11 | air |  |
| 12 | 8.94 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -21.027 | 1.65 | air | asphere |
| 14 | infinity | 0.75 | air | stop |
| 15 | 17.664 | 0.5 | 2.00069 / 25.5 | element 8 |
| 16 | 8.138 | 0.4 | air |  |
| 17 | -107.353 | 1.4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -9.947 | d18 | air | asphere |
| 19 | -560.775 | 0.4 | 1.883 / 40.8 | element 10 |
| 20 | 21.218 | d20 | air |  |
| 21 | 13.896 | 2.3 | 1.7725 / 49.6 | element 11 |
| 22 | -26.822 | 0.5 | 1.95906 / 17.5 | element 12 |
| 23 | -98.165 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 1.20295 | -3.13497E-04 | 3.30163E-05 | -4.62191E-06 | 5.33639E-07 |
| 13 | 0 | 5.57248E-04 | 5.1038E-05 | -6.9399E-06 | 7.43809E-07 |
| 17 | 0 | 1.31763E-03 | 1.18715E-04 | -1.60305E-05 | 1.80456E-06 |
| 18 | -8.47047 | -2.95153E-04 | 1.25583E-04 | -1.2808E-05 | 1.42877E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.62 | mm | 0.0385 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.72 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.88 | mm | 0.0995 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.75 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.85 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 71 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.94 | mm | 0.0355 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.12 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.89496): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 5.898): paraxial focus from the rounded table gives 5.90,
  printed BF 5.94 equals the rounded spaces.
