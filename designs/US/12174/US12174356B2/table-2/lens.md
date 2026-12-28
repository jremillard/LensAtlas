# Zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5

- lens: US12174356B2/table-2
- source: US12174356B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 43.65
- f_number: 4.56 to 6.5
- half_field_deg: 33.78 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capturing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 18.53 to 43.65
mm at f/4.56 to 6.5, with a half field of 33.78 to 17.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 18.53 | 4.56 | 33.78 | 28.48 | 1.53 | 8.52 | 28.48 |
| 2 | 30 | 5.48 | 24.48 | 10.86 | 1.64 | 8.41 | 38.21 |
| 3 | 43.65 | 6.5 | 17.38 | 1.48 | 2.28 | 7.77 | 47.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.941 | 1 | 1.63854 / 55.4 | element 1 |
| 2 | 12.045 | 7.49 | air |  |
| 3 | -1000 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 33.26 | 0.4 | air | asphere |
| 5 | 46.469 | 1.94 | 1.84666 / 23.8 | element 3 |
| 6 | 174.749 | d6 | air |  |
| 7 | 139.916 | 1.73 | 1.6968 / 55.5 | element 4 |
| 8 | -44.483 | 1 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 16.314 | 2.57 | 1.7725 / 49.6 | element 5 |
| 11 | 156.41 | d11 | air |  |
| 12 | -384.505 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | 20.582 | d13 | air |  |
| 14 | -312.236 | 2.08 | 1.5311 / 55.9 | element 7, asphere |
| 15 | -28.811 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.41463E-04 | 7.66013E-07 | -1.2719E-09 | -1.10963E-11 |
| 4 | 0 | -1.69055E-04 | 8.63631E-07 | -2.53183E-09 | -7.27576E-12 |
| 14 | 0 | -9.44164E-06 | 5.54551E-07 | -1.94972E-08 | 2.35602E-10 |
| 15 | 0 | 3.12388E-05 | 2.318E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.48 | mm | 0.114 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.78 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.21 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.48 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.77 | mm | 0.191 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 11.2885): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 13.359): printed image height 13.66 mm; the real chief ray
  at the printed paraxial half angle gives 13.36 mm (distortion).
