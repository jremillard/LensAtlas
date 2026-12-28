# Zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.79 to 1.85

- lens: US9958654B2/data-2
- source: US9958654B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.29 to 15.96
- f_number: 1.79 to 1.85
- half_field_deg: 25.58 to 5.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.29 to 15.96
mm at f/1.79 to 1.85, with a half field of 25.58 to 5.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.29 | 1.79 | 25.58 | 0.63 | 7.87 | 2.88 | 2.76 |
| 2 | 8.13 | 1.85 | 10.97 | 5.21 | 3.29 | 1.95 | 3.69 |
| 3 | 15.96 | 1.85 | 5.64 | 7.79 | 0.71 | 2.43 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.734 | 0.7 | 1.95906 / 17.5 | element 1 |
| 2 | 20.253 | 2.25 | 1.7725 / 49.6 | element 2 |
| 3 | -44.522 | 0.15 | air |  |
| 4 | 10.096 | 1.5 | 1.91082 / 35.3 | element 3 |
| 5 | 17.216 | d5 | air |  |
| 6 | 23.597 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 4.505 | 1.95 | air |  |
| 8 | -6.366 | 0.45 | 1.6968 / 55.5 | element 5 |
| 9 | 10.182 | 0.73 | air |  |
| 10 | 12.705 | 0.81 | 1.95906 / 17.5 | element 6 |
| 11 | -455.829 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.559 | 1.94 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -21.988 | 0.15 | air | asphere |
| 15 | 10.784 | 0.45 | 1.80809 / 22.8 | element 8 |
| 16 | 4.101 | d16 | air |  |
| 17 | 8.435 | 1.83 | 1.76802 / 49.2 | element 9, asphere |
| 18 | -5.764 | 0.45 | 1.95906 / 17.5 | element 10 |
| 19 | -13.177 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.05005E-03 | -7.31739E-05 | 9.07374E-06 | -7.62482E-07 |
| 14 | 0 | 8.7454E-04 | -2.6977E-05 | 0 | 0 |
| 17 | 0 | -6.97273E-04 | 7.97059E-05 | -2.48511E-05 | 1.76575E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.29 | mm | 0.0132 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.58 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.13 | mm | 0.0325 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.32 | mm | 0.0213 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.97 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.85 | mm | 0.0194 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.64 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.48444): the printed height is that without distortion.
