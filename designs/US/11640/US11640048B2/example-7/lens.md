# Zoom lens, 12 elements, 103.01 to 388.49 mm, f/5.66 to 8.24

- lens: US11640048B2/example-7
- source: US11640048B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.01 to 388.49
- f_number: 5.66 to 8.24
- half_field_deg: 11.86 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 12 elements and 2 aspheric surfaces. The focal length
is 103.01 to 388.49 mm at f/5.66 to 8.24, with a half field of 11.86 to 3.19 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103.01 | 5.66 | 11.86 | 3.83 | 43.74 | 13.89 | 19.04 | 8.35 | 38.75 |
| 2 | 200 | 6.74 | 6.17 | 54.48 | 29.71 | 8.93 | 11.26 | 16.13 | 57.75 |
| 3 | 388.49 | 8.24 | 3.19 | 85.07 | 1.96 | 6.36 | 2 | 25.39 | 88.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.278 | 2.21 | 1.834 / 37.2 | element 1 |
| 2 | 60.254 | 7.53 | 1.497 / 81.5 | element 2 |
| 3 | -315.072 | d3 | air |  |
| 4 | -100.246 | 1.2 | 1.72916 / 54.7 | element 3 |
| 5 | 30.087 | 0.09 | air |  |
| 6 | 30.234 | 2.96 | 1.90366 / 31.3 | element 4 |
| 7 | 70.606 | d7 | air |  |
| 8 | 34.152 | 5.57 | 1.48749 / 70.2 | element 5 |
| 9 | -55.107 | 0.19 | air |  |
| 10 | 42.435 | 2.98 | 1.56883 / 56.4 | element 6 |
| 11 | 648.789 | 1.29 | air |  |
| 12 | -60.449 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | 86.353 | 3.89 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 43.048 | 1.46 | 2.001 / 29.1 | element 8 |
| 16 | 26.165 | 5.88 | air |  |
| 17 | 40.924 | 3.55 | 1.57099 / 50.8 | element 9 |
| 18 | -59.762 | d18 | air |  |
| 19 | -155.948 | 2.07 | 1.84666 / 23.8 | element 10 |
| 20 | -46.076 | 1.06 | air |  |
| 21 | -47.036 | 1.2 | 1.72916 / 54.7 | element 11 |
| 22 | 49.263 | d22 | air |  |
| 23 | -53.987 | 1.42 | 1.5311 / 55.9 | element 12, asphere |
| 24 | -88.772 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 0 | -2.02738E-05 | 1.15136E-07 | -1.58449E-10 |
| 24 | 0 | -1.75544E-05 | 1.08061E-07 | -1.59945E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.01 | mm | 0.412 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.75 | mm | 0.155 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.75 | mm | 0.231 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 388.49 | mm | 1.55 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 88.07 | mm | 0.352 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.3344), `ih_3` (calculated 22.1912): the printed height
  is that without distortion.
