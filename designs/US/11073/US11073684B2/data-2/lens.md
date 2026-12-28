# Zoom lens, 11 elements, 16.37 to 53.28 mm, f/3.84 to 5.84

- lens: US11073684B2/data-2
- source: US11073684B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.37 to 53.28
- f_number: 3.84 to 5.84
- half_field_deg: 31.42 to 10.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 16.37 to 53.28
mm at f/3.84 to 5.84, with a half field of 31.42 to 10.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d14 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.37 | 3.84 | 31.42 | 1 | 20.26 | 6.26 | 2.22 | 35.6 |
| 2 | 34.52 | 4.98 | 16.16 | 15.73 | 6.37 | 6.33 | 1.85 | 50.02 |
| 3 | 53.28 | 5.84 | 10.63 | 27.04 | 2.3 | 6.54 | 1.27 | 59.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.263 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 38.708 | 5.77 | 1.6516 / 58.5 | element 2 |
| 3 | 307.011 | d3 | air |  |
| 4 | 38.523 | 1.1 | 1.95375 / 32.3 | element 3, asphere |
| 5 | 10.858 | 6.82 | air |  |
| 6 | -40.949 | 0.9 | 1.65844 / 50.9 | element 4 |
| 7 | 27.291 | 1 | air |  |
| 8 | 22.625 | 2.65 | 1.89286 / 20.4 | element 5 |
| 9 | 346.462 | d9 | air |  |
| 10 | -144.105 | 1.5 | 1.48749 / 70.2 | element 6 |
| 11 | -31.973 | 1.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -34.224 | 0.8 | 1.7725 / 49.6 | element 7 |
| 14 | -267.275 | d14 | air |  |
| 15 | 11.193 | 4.16 | 1.497 / 81.5 | element 8 |
| 16 | 82.62 | 0.3 | air |  |
| 17 | 21.75 | 4.18 | 1.53775 / 74.7 | element 9 |
| 18 | -18.579 | 1 | 1.90366 / 31.3 | element 10 |
| 19 | -25.563 | 0.54 | air |  |
| 20 | -95.955 | 1 | 1.8322 / 40.1 | element 11, asphere |
| 21 | 30.818 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.40292E-06 | -1.0186E-08 | 9.24689E-12 | 0 | 0 |
| 20 | 0 | -2.08307E-04 | 2.9106E-06 | -1.29153E-07 | 3.29179E-09 | -3.47581E-11 |
| 21 | -39.1679 | 1.29989E-04 | 7.26953E-07 | -4.36629E-08 | 2.14923E-09 | -2.27788E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.37 | mm | 0.0655 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.6 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.42 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.52 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.02 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.16 deg, position 2 | 10 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.28 | mm | 0.213 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.56 | mm | 0.238 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.63 deg, position 3 | 10 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 9.55688): the printed height is that without distortion.
