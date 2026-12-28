# Zoom lens, 8 elements, 3.69 to 18.4 mm, f/2.88 to 6.06

- lens: US8988782B2/example-2
- source: US8988782B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 18.4
- f_number: 2.88 to 6.06
- half_field_deg: 41.83 to 11.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 7 aspheric surfaces. The focal length is 3.69 to 18.4 mm
at f/2.88 to 6.06, with a half field of 41.83 to 11.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.88 | 41.83 | 17.04 | 1.13 | 1.91 | 3.49 |
| 2 | 10.9 | 4.47 | 19.57 | 3.27 | 7.25 | 4.06 | 3.71 |
| 3 | 18.4 | 6.06 | 11.89 | 1 | 9.35 | 11.07 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7807.084 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.673 | 2.37 | air | asphere |
| 3 | 10.081 | 1.72 | 2.00272 / 19.3 | element 2 |
| 4 | 21.746 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.04 | 1.37 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -392.818 | 0.2 | air | asphere |
| 8 | 8.66 | 1.1 | 1.497 / 81.5 | element 4 |
| 9 | 28.543 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.683 | 1.15 | air |  |
| 11 | -39.858 | 0.94 | 1.58313 / 59.4 | element 6 |
| 12 | -6.785 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 19.51 | 0.7 | 1.55332 / 71.7 | element 7 |
| 15 | 10.124 | d15 | air | asphere |
| 16 | 25.156 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -17.162 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 724930 | -1.88665E-04 | 2.73911E-06 | -2.5309E-08 | 9.06436E-11 |
| 2 | -1.6752 | 8.08558E-04 | -1.57124E-05 | 3.07847E-07 | -3.32322E-09 |
| 6 | -0.174492 | -2.32209E-04 | -8.18348E-06 | 2.12952E-06 | -2.04114E-07 |
| 7 | 10841 | 5.10371E-04 | -1.13661E-05 | 3.35957E-06 | -3.27356E-07 |
| 12 | 0.00251329 | -1.62065E-04 | 1.08181E-05 | -6.6936E-06 | 6.63731E-07 |
| 15 | 0.65568 | -1.5242E-04 | 1.25338E-05 | -1.70536E-06 | 8.11329E-08 |
| 17 | 0.938925 | 4.12324E-04 | -1.82379E-05 | 6.72135E-07 | -9.42781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.83 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.62 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.57 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.4 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.89 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.84959), `ih_3` (calculated 3.98919): the printed height
  is that without distortion.
