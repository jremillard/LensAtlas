# Zoom lens, 10 elements, 2.89 to 91.93 mm, f/1.85 to 4.5

- lens: US9470904B2/example-5
- source: US9470904B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.89 to 91.93
- f_number: 1.85 to 4.5
- half_field_deg: 32.49 to 0.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 2.89 to 91.93
mm at f/1.85 to 4.5, with a half field of 32.49 to 0.98 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.89 | 1.85 | 32.49 | 0.5 | 26.75 | 7.88 | 7.16 |
| 2 | 24.97 | 3.97 | 3.63 | 20.28 | 6.97 | 3.24 | 11.8 |
| 3 | 91.93 | 4.5 | 0.98 | 25.22 | 2.03 | 12.91 | 2.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.532 | 1.05 | 1.84666 / 23.9 | element 1 |
| 2 | 23.721 | 4.3 | 1.60311 / 60.6 | element 2 |
| 3 | -565.239 | 0.17 | air |  |
| 4 | 22.127 | 2.4 | 1.713 / 53.9 | element 3 |
| 5 | 51.705 | d5 | air |  |
| 6 | 25.787 | 0.6 | 1.804 / 46.6 | element 4 |
| 7 | 4.719 | 3.2 | air |  |
| 8 | -22.341 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 12.378 | 0.55 | air |  |
| 10 | 9.826 | 1.45 | 1.95906 / 17.5 | element 6 |
| 11 | 26.22 | d11 | air |  |
| 12 | infinity | 1.11 | air | stop |
| 13 | 12.201 | 0.6 | 1.95906 / 17.5 | element 7 |
| 14 | 9.418 | 2.35 | 1.58313 / 59.4 | element 8 |
| 15 | -37.342 | d15 | air | asphere |
| 16 | 9.392 | 0.6 | 1.90366 / 31.3 | element 9 |
| 17 | 5.873 | 2.55 | 1.48749 / 70.2 | element 10 |
| 18 | -16.905 | d18 | air |  |
| 19 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | -6.30551 | 1.22507E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.89 | mm | 0.0116 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.49 deg, position 1 | 1.76 | mm | 0.0352 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.97 | mm | 0.0999 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.94 | mm | 0.0558 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.63 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 91.93 | mm | 0.368 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.28 | mm | 0.046 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.98 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
