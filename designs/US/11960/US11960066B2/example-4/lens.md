# Zoom lens, 16 elements, 28.84 to 67.79 mm, f/2.9

- lens: US11960066B2/example-4
- source: US11960066B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 67.79
- f_number: 2.9
- half_field_deg: 34.71 to 16.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements and 2 aspheric surfaces. The focal length is 28.84 to 67.79 mm at f/2.9, with a half
field of 34.71 to 16.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d18 | d20 | d23 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 2.9 | 34.71 | 1 | 27.04 | 3.47 | 15.58 | 1.13 | 11.36 | 12.51 |
| 2 | 46.89 | 2.9 | 23.13 | 13.89 | 12.25 | 6.93 | 9 | 2.86 | 12.4 | 20.74 |
| 3 | 67.79 | 2.9 | 16.22 | 24.42 | 5.09 | 13.04 | 1.27 | 1.28 | 16.19 | 27.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.752 | 2.1 | 1.84666 / 23.8 | element 1 |
| 2 | 51.859 | 8.31 | 1.6968 / 55.5 | element 2 |
| 3 | -479.946 | d3 | air |  |
| 4 | 126.411 | 1.5 | 1.6516 / 58.5 | element 3 |
| 5 | 20.764 | 7.3 | air |  |
| 6 | -69.567 | 1.3 | 1.59282 / 68.6 | element 4 |
| 7 | 31.197 | 6.27 | 1.834 / 37.2 | element 5 |
| 8 | -149.658 | 2.35 | air |  |
| 9 | -28.416 | 1.3 | 1.497 / 81.5 | element 6 |
| 10 | -218.301 | d10 | air |  |
| 11 | 68.216 | 3.82 | 1.497 / 81.5 | element 7 |
| 12 | -122.027 | 2 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 71.871 | 1.25 | 1.8061 / 40.9 | element 8 |
| 15 | 38.009 | 5.48 | 1.497 / 81.5 | element 9 |
| 16 | -126.656 | 0.5 | air |  |
| 17 | 48.382 | 4.76 | 1.59282 / 68.6 | element 10 |
| 18 | -116.174 | d18 | air |  |
| 19 | -62.029 | 1.3 | 1.85025 / 30.1 | element 11 |
| 20 | -158.006 | d20 | air |  |
| 21 | 36.456 | 1.4 | 1.83481 / 42.7 | element 12 |
| 22 | 19.142 | 7.88 | 1.59282 / 68.6 | element 13 |
| 23 | -103.001 | d23 | air |  |
| 24 | -839.204 | 1.3 | 1.618 / 63.4 | element 14 |
| 25 | 50.474 | d25 | air |  |
| 26 | -55.814 | 2 | 1.5311 / 55.9 | element 15, asphere |
| 27 | 297.774 | 0.2 | air | asphere |
| 28 | 52.015 | 5.49 | 1.497 / 81.5 | element 16 |
| 29 | -870.096 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | -6.72296E-05 | 1.9984E-07 | -2.01249E-11 | -5.49137E-13 |
| 27 | 0 | -4.73615E-05 | 2.37281E-07 | -2.89941E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.51 | mm | 0.05 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.71 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 46.89 | mm | 0.188 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.74 | mm | 0.083 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.79 | mm | 0.271 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.26 | mm | 0.109 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
