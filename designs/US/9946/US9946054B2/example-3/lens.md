# Zoom lens, 15 elements, 3.69 to 259 mm, f/3.3 to 6.9

- lens: US9946054B2/example-3
- source: US9946054B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 259
- f_number: 3.3 to 6.9
- half_field_deg: 38.45 to 0.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 3.69 to 259 mm
at f/3.3 to 6.9, with a half field of 38.45 to 0.86 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 3.3 | 38.45 | 0.65 | 44.87 | 5.04 | 2.12 | 4.99 | 9 |
| 2 | 30.91 | 5.7 | 7.14 | 47.56 | 5.4 | 5.94 | 13.04 | 13.43 | 15.15 |
| 3 | 259 | 6.9 | 0.86 | 76.12 | 0.62 | 0.46 | 22.37 | 22.37 | 5.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.566 | 1.5 | 1.91082 / 35.3 | element 1 |
| 2 | 63.355 | 0.95 | air |  |
| 3 | 78.055 | 4.2 | 1.497 / 81.5 | element 2 |
| 4 | -323.701 | 0.05 | air |  |
| 5 | 46.999 | 4.95 | 1.43875 / 94.9 | element 3 |
| 6 | 474.045 | d6 | air |  |
| 7 | -183.661 | 0.69 | 1.83481 / 42.7 | element 4 |
| 8 | 9.222 | 3.7 | air |  |
| 9 | -42.014 | 0.55 | 1.804 / 46.6 | element 5 |
| 10 | 119.053 | 1.67 | air |  |
| 11 | -17.906 | 0.55 | 1.83481 / 42.7 | element 6 |
| 12 | -50.713 | 0.05 | air |  |
| 13 | 41.805 | 1.71 | 1.95906 / 17.5 | element 7 |
| 14 | -61.232 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.412 | 2.76 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -281.013 | 2.23 | air | asphere |
| 18 | 28.652 | 0.5 | 1.7725 / 49.6 | element 9 |
| 19 | 9.941 | 0.45 | air |  |
| 20 | 12.685 | 0.5 | 1.80518 / 25.4 | element 10 |
| 21 | 9.079 | 3.68 | 1.497 / 81.5 | element 11 |
| 22 | -21.396 | d22 | air |  |
| 23 | -87.387 | 0.35 | 1.7725 / 49.6 | element 12 |
| 24 | 11.174 | 1.25 | 1.6727 / 32.1 | element 13 |
| 25 | 47.322 | d25 | air |  |
| 26 | 23.524 | 2.8 | 1.7432 / 49.3 | element 14 |
| 27 | -21.546 | 0.46 | 1.95906 / 17.5 | element 15 |
| 28 | -44.702 | d28 | air |  |
| 29 | infinity | 1 | 1.51633 / 64.1 |  |
| 30 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -3.46811E-05 | -1.80893E-06 | -9.81749E-09 |
| 17 | 0 | 7.91618E-05 | -2.38849E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.06 | mm | 0.0442 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.45 deg, position 1 | 2.93 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 30.91 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.21 | mm | 0.0688 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.14 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 259 | mm | 1.04 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.34 | mm | 0.13 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.86 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.41657): the printed height is that without distortion.
