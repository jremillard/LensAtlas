# Zoom lens, 12 elements, 5.62 to 129.22 mm, f/1.65 to 3.5

- lens: US9804369B2/embodiment-2
- source: US9804369B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.62 to 129.22
- f_number: 1.65 to 3.5
- half_field_deg: 38.68 to 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.62 to 129.22 mm at f/1.65
to 3.5, with a half field of 38.68 to 1.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.62 | 1.65 | 38.68 | 0.6 | 34.95 | 6.71 | 10.89 | 9.47 |
| 2 | 45.7 | 3.17 | 5.62 | 28.41 | 7.14 | 3.64 | 6.54 | 16.87 |
| 3 | 129.22 | 3.5 | 1.99 | 34.52 | 1.04 | 1 | 20.03 | 6.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.044 | 1.7 | 1.85478 / 24.8 | element 1 |
| 2 | 44.859 | 8.08 | 1.497 / 81.5 | element 2 |
| 3 | 445.709 | 0.21 | air |  |
| 4 | 45.918 | 5.07 | 1.497 / 81.5 | element 3 |
| 5 | 210.585 | 0.14 | air |  |
| 6 | 41.227 | 3.17 | 1.6968 / 55.5 | element 4 |
| 7 | 88.862 | d7 | air |  |
| 8 | 125.485 | 0.7 | 1.95375 / 32.3 | element 5 |
| 9 | 9.448 | 3.33 | air |  |
| 10 | 66.994 | 0.6 | 1.83481 / 42.7 | element 6 |
| 11 | 19.181 | 2.69 | air |  |
| 12 | -20.299 | 0.6 | 1.83481 / 42.7 | element 7 |
| 13 | 3199.02 | 0.15 | air |  |
| 14 | 33.079 | 2.16 | 1.95906 / 17.5 | element 8 |
| 15 | -46.222 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 12.189 | 5.17 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -50.49 | 2.45 | air | asphere |
| 19 | 19.252 | 0.7 | 2.00069 / 25.5 | element 10 |
| 20 | 10.749 | d20 | air |  |
| 21 | 18.657 | 4 | 1.55332 / 71.7 | element 11, asphere |
| 22 | -13.126 | 0.7 | 2.00069 / 25.5 | element 12 |
| 23 | -21.373 | d23 | air |  |
| 24 | infinity | 2.08 | 1.515 / 70 |  |
| 25 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 17 | -0.95739 | 1.37191E-05 | 0 | 9.43502E-07 | 0 | 8.8144E-09 | 0 |
| 18 | -15.0396 | 2.99426E-05 | 0 | 2.20054E-06 | 0 | -4.82016E-09 | 0 |
| 21 | -0.24887 | 0 | -4.40444E-06 | 0 | 7.36682E-09 | 0 | 5.76115E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.62 | mm | 0.0225 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.64 | mm | 0.0586 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.68 deg, position 1 | 4.5 | mm | 0.09 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 45.7 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.05 | mm | 0.0882 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.62 deg, position 2 | 4.5 | mm | 0.09 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 129.22 | mm | 0.517 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.21 | mm | 0.0646 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.99 deg, position 3 | 4.5 | mm | 0.09 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 4.22455): the printed height is that without distortion.
