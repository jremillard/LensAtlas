# Zoom lens, 18 elements, 18.562 to 136.429 mm, f/3.56 to 5.72

- lens: US12222478B2/example-2
- source: US12222478B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.562 to 136.429
- f_number: 3.56 to 5.72
- half_field_deg: 39.86 to 5.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 18 elements and one aspheric surface. The focal length is
18.562 to 136.429 mm at f/3.56 to 5.72, with a half field of 39.86 to 5.96 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.562 | 3.565 | 39.864 | 2.566 | 29.462 | 2.267 | 9.761 | 38.330844 |
| 2 | 35.21 | 4.261 | 21.9235 | 18.23 | 16.684 | 5.702 | 6.327 | 47.729943 |
| 3 | 136.429 | 5.725 | 5.957 | 53.226 | 3.112 | 11.422 | 0.607 | 64.149409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.0697 | 2 | 1.80518 / 25.45 | element 1 |
| 2 | 72.859 | 6.8 | 1.60311 / 60.69 | element 2 |
| 3 | -2257.7964 | 0.1 | air |  |
| 4 | 65.6857 | 4.95 | 1.66106 / 56.09 | element 3 |
| 5 | 237.7039 | d5 | air |  |
| 6 | 170.0015 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 152.1548 | 1.2 | 1.8061 / 40.97 | element 5 |
| 8 | 14.7984 | 6.03 | air |  |
| 9 | -50.4031 | 1 | 1.8061 / 40.97 | element 6 |
| 10 | 41.8265 | 0.43 | air |  |
| 11 | 28.2564 | 5.33 | 1.84666 / 23.78 | element 7 |
| 12 | -39.959 | 1 | 1.7725 / 49.62 | element 8 |
| 13 | 103.3345 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 66.9019 | 2.93 | 1.48749 / 70.31 | element 9 |
| 16 | -27.8566 | 0.1 | air |  |
| 17 | 23.3529 | 3.85 | 1.59319 / 67.9 | element 10 |
| 18 | -23.3445 | 1 | 1.7552 / 27.57 | element 11 |
| 19 | 172.4442 | d19 | air |  |
| 20 | -28.4617 | 1.18 | 1.7725 / 49.62 | element 12 |
| 21 | 18.928 | 3 | 1.85026 / 32.35 | element 13 |
| 22 | 225.6811 | 0.5 | air |  |
| 23 | -62.9665 | 2.4 | 1.7552 / 27.57 | element 14 |
| 24 | -23.411 | 0.43 | air |  |
| 25 | -55.8119 | 1 | 1.8061 / 40.97 | element 15 |
| 26 | 107.8898 | 0.8 | air |  |
| 27 | infinity | d27 | air |  |
| 28 | 259.7339 | 4.03 | 1.54814 / 45.79 | element 16 |
| 29 | -24.9383 | 0.4 | air |  |
| 30 | 69.1496 | 6.43 | 1.48749 / 70.31 | element 17 |
| 31 | -17.3355 | 1.3 | 1.90366 / 31.27 | element 18 |
| 32 | -57.9246 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.49E-06 | -3.19E-08 | 1.01E-10 | -1.8E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.562 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.33 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.864 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35.21 | mm | 0.141 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.731 | mm | 0.191 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.9235 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 136.429 | mm | 0.546 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.149 | mm | 0.257 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.957 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
