# Zoom lens, 13 elements, 4 to 10.42 mm, f/1.6 to 2.4

- lens: US9964743B2/embodiment-4
- source: US9964743B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4 to 10.42
- f_number: 1.6 to 2.4
- half_field_deg: 36.87 to 16.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4 to 10.42 mm
at f/1.6 to 2.4, with a half field of 36.87 to 16.06 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.6 | 36.87 | 0.56 | 36.86 | 12.85 | 9.01 |
| 2 | 39.11 | 2.8 | 4.39 | 25.48 | 5.57 | 10.61 | 17.63 |
| 3 | 160 | 5 | 1.07 | 31.71 | 1.79 | 22.48 | 3.31 |
| 4 | 10.42 | 2.4 | 16.06 | 13.02 | 17.46 | 15.23 | 13.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.28 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 38.238 | 4.96 | 1.497 / 81.5 | element 2 |
| 3 | 281.483 | 0.15 | air |  |
| 4 | 40.684 | 3.66 | 1.59522 / 67.7 | element 3 |
| 5 | 162.362 | 0.1 | air |  |
| 6 | 34.31 | 2.65 | 1.59522 / 67.7 | element 4 |
| 7 | 71.759 | d7 | air |  |
| 8 | 91.52 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.681 | 3.94 | air |  |
| 10 | -35.331 | 0.4 | 2.001 / 29.1 | element 6 |
| 11 | 24.848 | 0.12 | air |  |
| 12 | 15.267 | 3.65 | 1.95906 / 17.5 | element 7 |
| 13 | -14.528 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 85.889 | d14 | air |  |
| 15 | 11.636 | 3.49 | 1.58313 / 59.4 | element 9, asphere |
| 16 | -62.849 | 0.1 | air | asphere |
| 17 | 16.494 | 0.55 | 1.85478 / 24.8 | element 10 |
| 18 | 10.756 | 2.84 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 15.578 | 3.07 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -10.721 | 0.5 | 1.85478 / 24.8 | element 12 |
| 22 | -17.684 | d22 | air |  |
| 23 | 60.499 | 0.5 | 1.7725 / 49.6 | element 13 |
| 24 | 16.528 | 0.5 | air |  |
| 25 | infinity | 1.44 | 1.515 / 70 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.267885 | -3.58308E-05 | -7.82696E-08 | -9.17088E-10 |
| 16 | -1.98824 | 4.28658E-05 | -1.29362E-07 | 0 |
| 20 | -3.20117 | 5.14241E-05 | -3.01652E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.45 | mm | 0.0098 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.87 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 39.11 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.45 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.39 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 160 | mm | 0.64 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.45 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.07 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 10.42 | mm | 0.0417 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.45 | mm | 0.0098 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 16.06 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.74297): the printed height is that without distortion.
