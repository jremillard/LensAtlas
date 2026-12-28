# Zoom lens, 10 elements, 2.77 to 13.44 mm, f/1.69 to 1.75

- lens: US9958654B2/data-6
- source: US9958654B2
- example: Numerical Data 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.77 to 13.44
- f_number: 1.69 to 1.75
- half_field_deg: 29.62 to 6.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.77 to 13.44
mm at f/1.69 to 1.75, with a half field of 29.62 to 6.69 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 2.77 | 1.69 | 29.62 | 0.5 | 6.95 | 2.11 | 2.88 |
| 2 | 7.13 | 1.84 | 12.46 | 4.5 | 2.95 | 1.35 | 3.64 |
| 3 | 13.44 | 1.75 | 6.69 | 6.75 | 0.7 | 1.76 | 3.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.889 | 0.6 | 1.95906 / 17.5 | element 1 |
| 2 | 12.411 | 0.41 | air |  |
| 3 | 13.052 | 2.52 | 1.72916 / 54.7 | element 2 |
| 4 | 135.45 | 0.15 | air |  |
| 5 | 11.165 | 1.88 | 1.91082 / 35.3 | element 3 |
| 6 | 37.394 | d6 | air |  |
| 7 | 37.584 | 0.35 | 1.83481 / 42.7 | element 4 |
| 8 | 3.744 | 1.94 | air |  |
| 9 | -9.743 | 0.3 | 1.59522 / 67.7 | element 5 |
| 10 | 6.983 | 0.6 | air |  |
| 11 | 7.029 | 0.8 | 1.95906 / 17.5 | element 6 |
| 12 | 15.544 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 3.84 | 1.79 | 1.6935 / 53.2 | element 7, asphere |
| 15 | 4.127 | d15 | air |  |
| 16 | 6.158 | 1.54 | 1.6935 / 53.2 | element 8, asphere |
| 17 | -6.88 | 0.73 | air | asphere |
| 18 | -11.247 | 0.3 | 1.95906 / 17.5 | element 9 |
| 19 | 12.353 | 1.56 | 1.7725 / 49.6 | element 10 |
| 20 | -7.805 | d20 | air |  |
| 21 | infinity | 0.8 | 1.51 / 60 |  |
| 22 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.48044E-03 | -2.76028E-05 | -1.12491E-05 | 3.42769E-07 |
| 16 | 0 | -1.25215E-03 | 1.54876E-04 | -3.90152E-05 | 7.59898E-06 |
| 17 | 0 | 1.46625E-03 | 1.86929E-04 | -5.88336E-05 | 1.03057E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.77 | mm | 0.0111 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.62 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 7.13 | mm | 0.0285 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.27 | mm | 0.0211 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.46 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 13.44 | mm | 0.0538 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.86 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.69 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.48485): the printed height is that without distortion.
