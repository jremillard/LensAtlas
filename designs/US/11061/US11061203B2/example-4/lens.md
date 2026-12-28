# Zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3

- lens: US11061203B2/example-4
- source: US11061203B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.35 to 49.4
- f_number: 1.75 to 4.3
- half_field_deg: 41.04 to 12.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal
length is 12.35 to 49.4 mm at f/1.75 to 4.3, with a half field of 41.04 to 12.28 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.35 | 1.75 | 41.04 | 46.75 | 1.34 | 1.66 | 10.69 | 1.5 |
| 2 | 24.78 | 2.8 | 23.46 | 24.85 | 12.33 | 19.52 | 2.73 | 2.5 |
| 3 | 49.4 | 4.3 | 12.28 | 2.95 | 35.03 | 18.99 | 2.73 | 2.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.43 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.329 | 12.15 | air |  |
| 3 | -56.059 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 99.972 | 1.25 | air |  |
| 5 | 52.095 | 3.18 | 1.89286 / 20.4 | element 3 |
| 6 | 158.838 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 47.544 | 6.25 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -70.35 | 4 | air | asphere |
| 10 | 26.719 | 4.89 | 1.497 / 81.5 | element 5 |
| 11 | -71.207 | 1.6 | air |  |
| 12 | 130.892 | 0.9 | 1.90366 / 31.3 | element 6 |
| 13 | 21.914 | 1.79 | air |  |
| 14 | 55.244 | 2.91 | 1.497 / 81.5 | element 7 |
| 15 | -39.195 | d15 | air |  |
| 16 | -33.133 | 0.8 | 1.497 / 81.5 | element 8 |
| 17 | 47.935 | 2.44 | 1.68893 / 31.1 | element 9 |
| 18 | 116.359 | d18 | air |  |
| 19 | 32.66 | 6.38 | 1.83481 / 42.7 | element 10 |
| 20 | -60.13 | 1.2 | 1.68893 / 31.1 | element 11 |
| 21 | 21.586 | 1.09 | air |  |
| 22 | 26.117 | 5.17 | 1.497 / 81.5 | element 12 |
| 23 | -40.854 | d23 | air |  |
| 24 | -26.074 | 1 | 1.497 / 81.5 | element 13 |
| 25 | -110.316 | d25 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.66569E-05 | -1.28563E-08 | -5.41482E-10 | 3.44305E-12 | -1.06396E-14 |
| 9 | 0 | -6.10487E-06 | -1.14451E-08 | -4.3786E-10 | 2.76154E-12 | -8.14534E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.35 | mm | 0.0494 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.04 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.78 | mm | 0.0991 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.29 | mm | 0.0292 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.46 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 49.4 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.03 | mm | 0.0281 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.28 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.52128), `ih_2` (calculated 10.2623): the printed height
  is that without distortion.
