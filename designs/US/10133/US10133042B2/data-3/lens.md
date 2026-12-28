# Zoom lens, 15 elements, 4.3 to 107.51 mm, f/1.6 to 2.8

- lens: US10133042B2/data-3
- source: US10133042B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 107.51
- f_number: 1.6 to 2.8
- half_field_deg: 32.42 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 4.3 to 107.51
mm at f/1.6 to 2.8, with a half field of 32.42 to 1.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 1.6 | 32.42 | 0.6 | 34.6 | 7.81 | 1.06 |
| 2 | 41.27 | 2.3 | 4.16 | 28.07 | 7.12 | 2.96 | 5.9 |
| 3 | 107.51 | 2.8 | 1.6 | 34.11 | 1.09 | 5.9 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.072 | 1.25 | 1.84666 / 23.9 | element 1 |
| 2 | 42.077 | 5.16 | 1.59522 / 67.7 | element 2 |
| 3 | 275.653 | 0.1 | air |  |
| 4 | 48.62 | 3.83 | 1.59522 / 67.7 | element 3 |
| 5 | 290.06 | 0.1 | air |  |
| 6 | 38.246 | 2.8 | 1.59522 / 67.7 | element 4 |
| 7 | 73.11 | d7 | air |  |
| 8 | 645.649 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.918 | 2.5 | air |  |
| 10 | -24.21 | 1.09 | 1.92286 / 18.9 | element 6 |
| 11 | -11.638 | 0.4 | 2.001 / 29.1 | element 7 |
| 12 | 36.437 | 0.2 | air |  |
| 13 | 17.325 | 2.38 | 1.92286 / 18.9 | element 8 |
| 14 | -13.083 | 0.4 | 2.001 / 29.1 | element 9 |
| 15 | -3317.995 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 11.297 | 5.24 | 1.76802 / 49.2 | element 10, asphere |
| 18 | -62.548 | 0.8 | air | asphere |
| 19 | 19.527 | 0.55 | 2.001 / 29.1 | element 11 |
| 20 | 9.075 | d20 | air |  |
| 21 | 11.849 | 3.34 | 1.76802 / 49.2 | element 12, asphere |
| 22 | -15.947 | 0.5 | 2.10205 / 16.8 | element 13 |
| 23 | -29.341 | d23 | air |  |
| 24 | 39.717 | 0.5 | 1.883 / 40.8 | element 14 |
| 25 | 8.483 | 1.35 | air |  |
| 26 | infinity | 9.5 | 1.95375 / 32.3 |  |
| 27 | infinity | 0.3 | air |  |
| 28 | 11.703 | 1.88 | 1.51742 / 52.4 | element 15 |
| 29 | -57.267 | 4.3 | air |  |
| 30 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.560023 | -1.74736E-05 | 7.47031E-08 | 4.61435E-10 | 3.61807E-12 |
| 18 | -10.2773 | 4.96465E-05 | -1.58566E-08 | 0 | 0 |
| 21 | -2.12509 | 9.388E-05 | -4.2159E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.42 deg, position 1 | 2.73 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 41.27 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.16 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 107.51 | mm | 0.43 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.75 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.6 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.50774): the printed height is that without distortion.
