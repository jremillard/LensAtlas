# Zoom lens, 16 elements, 18.54 to 194 mm, f/3.6 to 6.3

- lens: US9798123B2/table-9
- source: US9798123B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 194
- f_number: 3.6 to 6.3
- half_field_deg: 39.4 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 18.54 to 194 mm at f/3.6 to 6.3, with a half field of
39.4 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.6 | 39.4 | 2.205 | 24.656 | 2.665 | 7.64 | 38.405398 |
| 2 | 50.71 | 4.8 | 15.3 | 26.783 | 12.306 | 3.038 | 3.596 | 61.115834 |
| 3 | 194 | 6.3 | 4.1 | 51.799 | 2 | 3.022 | 2 | 89.331264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.45 | 1.96 | 1.85478 / 24.8 | element 1 |
| 2 | 61.367 | 8.225 | 1.497 / 81.6 | element 2 |
| 3 | -4190.847 | 0.1 | air |  |
| 4 | 60.029 | 5.948 | 1.7432 / 49.3 | element 3 |
| 5 | 222.877 | d5 | air |  |
| 6 | 53.278 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 14.574 | 6.374 | air |  |
| 8 | -39.158 | 1.5 | 1.83481 / 42.7 | element 5 |
| 9 | 31.847 | 0.1 | air |  |
| 10 | 25.689 | 5.694 | 1.84666 / 23.8 | element 6 |
| 11 | -57.592 | 1.184 | air |  |
| 12 | -23.847 | 0.8 | 1.804 / 46.6 | element 7 |
| 13 | 56.234 | 2.474 | 1.84666 / 23.8 | element 8 |
| 14 | -263.337 | d14 | air |  |
| 15 | infinity | 2.779 | air | stop |
| 16 | 16.66 | 3.943 | 1.55332 / 71.7 | element 9 |
| 17 | 88.163 | 0.1 | air | asphere |
| 18 | 23.945 | 1 | 1.883 / 40.8 | element 10 |
| 19 | 11.497 | 5.375 | 1.497 / 81.6 | element 11 |
| 20 | -68.734 | d20 | air |  |
| 21 | -30.574 | 1.26 | 1.741 / 52.7 | element 12 |
| 22 | 18.594 | 3.306 | 1.883 / 40.8 | element 13 |
| 23 | 1646.635 | d23 | air |  |
| 24 | 49.347 | 5.057 | 1.4971 / 81.6 | element 14, asphere |
| 25 | -24.804 | 0.1 | air | asphere |
| 26 | 232.936 | 4.651 | 1.64769 / 33.8 | element 15 |
| 27 | -21.935 | 1 | 1.85026 / 32.3 | element 16 |
| 28 | 116.467 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.177E-05 | 2.828E-09 | 0 | 0 |
| 24 | 0 | -2.175E-05 | 4.22E-08 | -1.076E-09 | 0 |
| 25 | 0 | 1.317E-05 | 4.759E-08 | -8.808E-10 | -3.995E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.41 | mm | 0.154 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.4 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 50.71 | mm | 0.203 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.12 | mm | 0.244 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.3 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.34 | mm | 0.357 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
