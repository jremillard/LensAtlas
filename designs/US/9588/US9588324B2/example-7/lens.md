# Zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-7
- source: US9588324B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 5.49 | 9.28 | 3.67 | 0.5 |
| 2 | 21.65 | 2.2 | 26.945 | 8.07 | 4.17 | 4.43 | 2.34 | 7.1 |
| 3 | 35.71 | 2.42 | 16.895 | 11.8 | 3.5 | 0.85 | 0.89 | 17.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.579 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 28.391 | 6.77 | 1.72916 / 54.68 | element 2 |
| 3 | 260.742 | d3 | air |  |
| 4 | -254.753 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 13.117 | 5.89 | air | asphere |
| 6 | 173.291 | 3.2 | 1.94595 / 17.98 | element 4 |
| 7 | -27.008 | 0.7 | 1.83481 / 42.71 | element 5 |
| 8 | -185.4 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -33.17 | d10 | air |  |
| 11 | 20.732 | 7 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -31.687 | 1 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 22.248 | 6.39 | 1.58313 / 59.38 | element 8 |
| 15 | -16.656 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 177.449 | 2 | air |  |
| 17 | -9100.541 | 0.7 | 1.85135 / 40.1 | element 10 |
| 18 | 18.293 | 7 | 1.58313 / 59.38 | element 11 |
| 19 | -17.226 | d19 | air | asphere |
| 20 | -23.885 | 2.38 | 1.94595 / 17.98 | element 12 |
| 21 | -17.364 | 1.39 | air |  |
| 22 | -42.826 | 1.8 | 1.63493 / 23.89 | element 13 |
| 23 | -21.908 | 1.46 | air |  |
| 24 | -14.714 | 0.8 | 1.85135 / 40.1 | element 14 |
| 25 | -240.607 | d25 | air | asphere |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.94028E-05 | -3.65147E-08 | 2.4288E-11 |
| 5 | 0 | -5.45404E-06 | 4.40518E-08 | 0 |
| 9 | 0 | 1.36061E-05 | 9.16295E-08 | 0 |
| 11 | 0 | -1.03446E-05 | 2.17942E-08 | -3.82013E-11 |
| 12 | 0 | 2.94461E-05 | -2.63599E-08 | 0 |
| 19 | 0 | 1.2953E-04 | 4.40349E-08 | 1.17715E-09 |
| 25 | 0 | -6.86053E-05 | 1.48065E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 21.65 | mm | 0.0866 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
