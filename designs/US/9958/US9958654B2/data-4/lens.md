# Zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.81 to 1.85

- lens: US9958654B2/data-4
- source: US9958654B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.29 to 15.96
- f_number: 1.81 to 1.85
- half_field_deg: 25.58 to 5.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.29 to 15.96
mm at f/1.81 to 1.85, with a half field of 25.58 to 5.64 degrees. The table gives 3 positions.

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
| 1 | 3.29 | 1.81 | 25.58 | 0.89 | 7.19 | 2.74 | 2.51 |
| 2 | 8.02 | 1.85 | 11.11 | 5.04 | 3.04 | 2.07 | 3.18 |
| 3 | 15.96 | 1.85 | 5.64 | 7.38 | 0.7 | 2.89 | 2.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.304 | 0.6 | 1.92286 / 18.9 | element 1 |
| 2 | 17.161 | 2.84 | 1.6968 / 55.5 | element 2 |
| 3 | -40.758 | 0.15 | air |  |
| 4 | 8.697 | 1.54 | 1.83481 / 42.7 | element 3 |
| 5 | 14.069 | d5 | air |  |
| 6 | 24.514 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 4.414 | 1.67 | air |  |
| 8 | -6.187 | 0.3 | 1.804 / 46.6 | element 5 |
| 9 | 9.946 | 0.69 | air |  |
| 10 | 14.456 | 1.72 | 1.95906 / 17.5 | element 6 |
| 11 | -27.501 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.049 | 1.63 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -21.633 | 0.15 | air | asphere |
| 15 | 8.016 | 0.35 | 1.85478 / 24.8 | element 8 |
| 16 | 3.391 | d16 | air |  |
| 17 | 8.435 | 2.08 | 1.76802 / 49.2 | element 9, asphere |
| 18 | -4.842 | 0.3 | 1.95906 / 17.5 | element 10 |
| 19 | -11.749 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.52327E-03 | -5.24695E-05 | 2.49217E-06 | -5.87029E-07 |
| 14 | 0 | 1.15533E-03 | -3.0211E-05 | 0 | 0 |
| 17 | 0 | -2.97933E-04 | 1.6286E-05 | -9.39247E-06 | 5.61671E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.29 | mm | 0.0132 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.58 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.02 | mm | 0.0321 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.81 | mm | 0.0192 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.11 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.99 | mm | 0.016 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.64 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.49779): the printed height is that without distortion.
