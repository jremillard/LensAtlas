# Zoom lens, 7 elements, 20.01 to 43.65 mm, f/4.6 to 6.5

- lens: US12174356B2/table-6
- source: US12174356B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.01 to 43.65
- f_number: 4.6 to 6.5
- half_field_deg: 31.79 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capturing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 20.01 to 43.65
mm at f/4.6 to 6.5, with a half field of 31.79 to 17.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 20.01 | 4.6 | 31.79 | 30.31 | 33.77 |
| 2 | 27 | 5.15 | 26.84 | 17.03 | 39.37 |
| 3 | 43.65 | 6.5 | 17.38 | 2.54 | 52.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.515 | 1 | 1.6779 / 55.3 | element 1 |
| 2 | 13.169 | 6.71 | air |  |
| 3 | -1000 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 45.486 | 0.4 | air | asphere |
| 5 | 23.627 | 2.02 | 2.00069 / 25.5 | element 3 |
| 6 | 34.676 | d6 | air |  |
| 7 | 115.005 | 1.73 | 1.72916 / 54.7 | element 4 |
| 8 | -48.763 | 1 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 14.904 | 2.63 | 1.72916 / 54.7 | element 5 |
| 11 | -272.635 | 1.63 | air |  |
| 12 | -35.401 | 0.7 | 1.90366 / 31.3 | element 6 |
| 13 | 17.894 | 4.57 | air |  |
| 14 | -80.549 | 2.34 | 1.5311 / 55.9 | element 7, asphere |
| 15 | -13.809 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.82744E-05 | -4.01528E-07 | 4.7013E-09 | -1.93064E-11 |
| 4 | 0 | -3.88075E-05 | -4.28587E-07 | 4.87774E-09 | -2.07859E-11 |
| 14 | 0 | -4.11964E-05 | 6.94293E-07 | -5.20928E-08 | 1.13182E-09 |
| 15 | 0 | -8.4943E-06 | -1.54892E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.01 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.77 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.79 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.37 | mm | 0.157 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.84 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.69 | mm | 0.211 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 11.3327), `ih_2` (calculated 13.096): the printed height is
  that without distortion.
