# Zoom lens, 21 elements, 24.74 to 269.98 mm, f/4.5 to 7.1

- lens: US11768361B2/example-4
- source: US11768361B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.74 to 269.98
- f_number: 4.5 to 7.1
- half_field_deg: 38.67 to 4.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 21 elements and 2 aspheric surfaces. The focal length is 24.74 to 269.98 mm at f/4.5 to 7.1,
with a half field of 38.67 to 4.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d30 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.74 | 4.5 | 38.67 | 0.85 | 22.69 | 15.27 | 6.77 | 8.13 | 13.5 |
| 2 | 79.99 | 5.6 | 15.14 | 33.41 | 10.6 | 5.24 | 3.26 | 13.4 | 47.65 |
| 3 | 269.98 | 7.1 | 4.58 | 80.4 | 3 | 1.03 | 1.6 | 18.19 | 65.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.83 | 1.9 | 1.95375 / 32.3 | element 1 |
| 2 | 94.73 | 7.83 | 1.497 / 81.5 | element 2 |
| 3 | -269.099 | 0.15 | air |  |
| 4 | 72.354 | 4.93 | 1.497 / 81.5 | element 3 |
| 5 | 175.838 | d5 | air |  |
| 6 | 184.18 | 1.25 | 1.883 / 40.8 | element 4 |
| 7 | 22.733 | 4.72 | air |  |
| 8 | -114.801 | 1.15 | 1.816 / 46.6 | element 5 |
| 9 | 32.066 | 3.03 | 1.89286 / 20.4 | element 6 |
| 10 | 53.73 | 0.2 | air |  |
| 11 | 36.255 | 3.71 | 1.85896 / 22.7 | element 7 |
| 12 | -134.742 | 2.72 | air |  |
| 13 | -35.468 | 1.05 | 1.883 / 40.8 | element 8 |
| 14 | 2278.179 | d14 | air |  |
| 15 | infinity | 0.21 | air | stop |
| 16 | 57.181 | 3.06 | 1.83481 / 42.7 | element 9 |
| 17 | -57.747 | 0.15 | air |  |
| 18 | 41.068 | 4.15 | 1.497 / 81.5 | element 10 |
| 19 | -31.694 | 1.78 | 2.00069 / 25.5 | element 11 |
| 20 | -106.535 | 1.28 | air |  |
| 21 | 333.024 | 1.33 | 2.00069 / 25.5 | element 12 |
| 22 | 53.972 | 2.2 | air |  |
| 23 | -36.939 | 0.8 | 1.53775 / 74.7 | element 13 |
| 24 | 51.235 | 2.66 | 2.00069 / 25.5 | element 14 |
| 25 | -267.988 | d25 | air |  |
| 26 | 35.662 | 6.3 | 1.59522 / 67.7 | element 15, asphere |
| 27 | -37.172 | 0.84 | air | asphere |
| 28 | -241.941 | 1 | 2.001 / 29.1 | element 16 |
| 29 | 41.065 | 8.38 | 1.48749 / 70.2 | element 17 |
| 30 | -27.647 | d30 | air |  |
| 31 | 47.747 | 2.6 | 1.85896 / 22.7 | element 18 |
| 32 | 235.002 | 0.9 | 1.91082 / 35.3 | element 19 |
| 33 | 28.115 | d33 | air |  |
| 34 | -39.766 | 1 | 1.95375 / 32.3 | element 20 |
| 35 | 36.123 | 5.55 | 1.85896 / 22.7 | element 21 |
| 36 | -73 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 0 | -1.08436E-05 | 4.17684E-09 | 1.56372E-10 | -1.3702E-12 | 3.08084E-15 |
| 27 | 0 | 1.71699E-05 | -8.18445E-09 | 1.2355E-10 | -1.04479E-12 | 2.33114E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.74 | mm | 0.099 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.67 deg, position 1 | 19.8 | mm | 0.396 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 79.99 | mm | 0.32 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.65 | mm | 0.191 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.14 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 269.98 | mm | 1.08 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.57 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.58 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.9919), `ih_2` (calculated 22.7252), `ih_3` (calculated
  22.5879): the printed height is that without distortion.
