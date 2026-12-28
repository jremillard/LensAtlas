# Zoom lens, 16 elements, 203 to 776 mm, f/6.43 to 9.18

- lens: US12742953B2/example-4
- source: US12742953B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 203 to 776
- f_number: 6.43 to 9.18
- half_field_deg: 6.08 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements and one aspheric surface. The focal length is 203 to 776 mm at f/6.43 to 9.18, with a
half field of 6.08 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d17 | d20 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 203 | 6.43 | 6.08 | 27.42 | 45.45 | 59.88 | 25.74 | 28.13 | 37 |
| 2 | 389.29 | 6.96 | 3.18 | 103.19 | 39.63 | 58.99 | 13.62 | 29.92 | 54.05 |
| 3 | 776 | 9.18 | 1.6 | 133.06 | 4.42 | 60.55 | 3 | 30.55 | 97.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.469 | 9.88 | 1.48749 / 70.2 | element 1 |
| 2 | -726.912 | 39.2 | air |  |
| 3 | 177.233 | 10.76 | 1.497 / 81.5 | element 2 |
| 4 | -193.647 | 2.7 | 1.6134 / 44.3 | element 3 |
| 5 | 242.431 | d5 | air |  |
| 6 | -142.676 | 2.27 | 1.84666 / 23.8 | element 4, asphere |
| 7 | -63.835 | 0.8 | 1.7725 / 49.6 | element 5 |
| 8 | 109.425 | d8 | air |  |
| 9 | 61.333 | 7.63 | 1.497 / 81.5 | element 6 |
| 10 | -92.115 | 0.55 | air |  |
| 11 | 1476.984 | 1.35 | 1.7725 / 49.6 | element 7 |
| 12 | 34.399 | 5.97 | 1.54072 / 47.2 | element 8 |
| 13 | -351.449 | 0.45 | air |  |
| 14 | 108.611 | 5.56 | 1.51823 / 58.9 | element 9 |
| 15 | -45.439 | 1.3 | 1.7725 / 49.6 | element 10 |
| 16 | -921.975 | 6.06 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 68.543 | 1.3 | 2.00069 / 25.5 | element 11 |
| 19 | 34.997 | 4.2 | 1.6134 / 44.3 | element 12 |
| 20 | -76.767 | d20 | air |  |
| 21 | -37.068 | 1.34 | 1.51742 / 52.4 | element 13 |
| 22 | -35.632 | 0.15 | air |  |
| 23 | 117.721 | 0.9 | 1.59522 / 67.7 | element 14 |
| 24 | 29.286 | d24 | air |  |
| 25 | -43.555 | 1.3 | 1.497 / 81.5 | element 15 |
| 26 | 43.555 | 5.02 | 1.72047 / 34.7 | element 16 |
| 27 | -318.157 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 2.4535E-07 | -4.04728E-11 | 1.59426E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203 | mm | 0.812 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.08 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 389.29 | mm | 1.56 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.05 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.18 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 776 | mm | 3.1 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.68 | mm | 0.391 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.6 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 22.1738): the printed height is that without distortion.
