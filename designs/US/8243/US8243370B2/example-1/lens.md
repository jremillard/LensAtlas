# Zoom lens, 7 elements, 4.94 to 21.85 mm, f/2.06 to 5.1

- lens: US8243370B2/example-1
- source: US8243370B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.94 to 21.85
- f_number: 2.06 to 5.1
- half_field_deg: 38.18 to 11.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 5 aspheric surfaces. The focal length is 4.94 to 21.85 mm at f/2.06 to 5.1, with a
half field of 38.18 to 11.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.94 | 2.06 | 38.18 | 22.49 | 4.17 | 3.55 |
| 2 | 13.39 | 3.64 | 19.07 | 5.83 | 15.56 | 3.52 |
| 3 | 21.85 | 5.1 | 11.96 | 2.05 | 26.96 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34077.164 | 1.4 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.147 | 2.37 | air | asphere |
| 3 | 11.574 | 2.3 | 1.94595 / 18 | element 2 |
| 4 | 23.631 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.4 | air |  |
| 7 | 8.527 | 2.7 | 1.6779 / 55.3 | element 3, asphere |
| 8 | 142.944 | 0.2 | air | asphere |
| 9 | 7.193 | 1.9 | 1.51633 / 64.1 | element 4 |
| 10 | 22.221 | 1 | 1.80518 / 25.4 | element 5 |
| 11 | 4.997 | 2.6 | air |  |
| 12 | 11.645 | 1.85 | 1.51823 / 58.9 | element 6 |
| 13 | -35.764 | 0.35 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 17.304 | 2 | 1.58913 / 61.3 | element 7, asphere |
| 16 | 75.747 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.32965E-04 | 2.62075E-06 | -2.16164E-08 | 5.85538E-11 |
| 2 | -2.06015 | 5.83062E-04 | -7.90703E-06 | 2.14886E-07 | -2.27615E-09 |
| 7 | -0.203607 | -7.7629E-05 | -1.74688E-07 | -1.69755E-07 | 2.201E-09 |
| 8 | 990.155 | -1.4713E-05 | -3.47189E-06 | 1.71944E-08 | -8.31011E-09 |
| 15 | 0.128502 | -7.91998E-06 | -1.79352E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.18 deg, position 1 | 3.89 | mm | 0.0778 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.39 | mm | 0.0536 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.07 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.85 | mm | 0.0874 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.96 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.31648), `ih_2` (calculated 4.48756): the printed height
  is that without distortion.
