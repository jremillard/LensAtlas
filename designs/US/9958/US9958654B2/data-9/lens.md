# Zoom lens, 10 elements, 3.09 to 31.19 mm, f/1.85 to 2.47

- lens: US9958654B2/data-9
- source: US9958654B2
- example: Numerical Data 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.09 to 31.19
- f_number: 1.85 to 2.47
- half_field_deg: 27.02 to 2.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.09 to 31.19
mm at f/1.85 to 2.47, with a half field of 27.02 to 2.89 degrees. The table gives 3 positions.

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
| 1 | 3.09 | 1.85 | 27.02 | 0.46 | 10.33 | 3.11 | 2.82 |
| 2 | 10.29 | 2.02 | 8.7 | 6.65 | 4.14 | 1.79 | 4.14 |
| 3 | 31.19 | 2.47 | 2.89 | 10.13 | 0.67 | 5.34 | 0.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.241 | 0.6 | 1.92286 / 18.9 | element 1 |
| 2 | 11.862 | 2.5 | 1.59522 / 67.7 | element 2 |
| 3 | 86.443 | 0.15 | air |  |
| 4 | 12.421 | 1.86 | 1.91082 / 35.3 | element 3 |
| 5 | 36.855 | d5 | air |  |
| 6 | 33.489 | 0.35 | 1.83481 / 42.7 | element 4 |
| 7 | 3.493 | 1.91 | air |  |
| 8 | -11.59 | 0.3 | 1.59522 / 67.7 | element 5 |
| 9 | 7.91 | 0.1 | air |  |
| 10 | 6.328 | 1.02 | 1.92286 / 18.9 | element 6 |
| 11 | 18.159 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.03 | 2.39 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -9.473 | 0.15 | air | asphere |
| 15 | 81.986 | 0.35 | 1.85478 / 24.8 | element 8 |
| 16 | 3.839 | d16 | air |  |
| 17 | 8.435 | 1.47 | 1.76802 / 49.2 | element 9, asphere |
| 18 | -8.231 | 0.3 | 1.95906 / 17.5 | element 10 |
| 19 | -16.551 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.44701E-03 | 5.78416E-05 | -5.51546E-06 | 8.28081E-07 |
| 14 | 0 | 2.73274E-03 | 1.12301E-04 | 0 | 0 |
| 17 | 0 | 5.07189E-04 | -4.63233E-04 | 1.41768E-04 | -1.65697E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.09 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.02 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.29 | mm | 0.0412 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.77 | mm | 0.0231 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.7 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 31.19 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.21 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.89 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.49526): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 2.19148): printed BF 2.21 is d19 0.58 + 0.8/1.51 + 1.10; the
  rounded tele data puts the paraxial focus at 2.19.
