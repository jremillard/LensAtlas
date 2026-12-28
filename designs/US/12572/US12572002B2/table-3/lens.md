# Zoom lens, 20 elements, 24.72 to 280 mm, f/4.12 to 6.49

- lens: US12572002B2/table-3
- source: US12572002B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 280
- f_number: 4.12 to 6.49
- half_field_deg: 37.29 to 4.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 20 elements and 2 aspheric surfaces. The focal length is 24.72 to 280 mm
at f/4.12 to 6.49, with a half field of 37.29 to 4.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.29 | 1.33 | 27.6 | 13.67 | 7.79 | 7.28 | 13.49 |
| 2 | 87.83 | 5.4 | 13.84 | 35.55 | 13.52 | 5.46 | 2.15 | 12.93 | 49.18 |
| 3 | 280 | 6.49 | 4.42 | 71.95 | 1.5 | 1.77 | 1.5 | 13.57 | 65.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.153 | 2.4 | 1.90366 / 31.3 | element 1 |
| 2 | 83.577 | 7.79 | 1.497 / 81.5 | element 2 |
| 3 | -490.175 | 0.15 | air |  |
| 4 | 80.287 | 6.18 | 1.497 / 81.5 | element 3 |
| 5 | 796.131 | d5 | air |  |
| 6 | -3122.129 | 1.75 | 1.76385 / 48.5 | element 4 |
| 7 | 27.84 | 5.7 | air |  |
| 8 | -75.75 | 1.4 | 1.62299 / 58.2 | element 5 |
| 9 | 29.61 | 4.42 | 1.89286 / 20.4 | element 6 |
| 10 | 648.455 | 1.9 | air |  |
| 11 | -51.882 | 1.2 | 1.8515 / 40.8 | element 7 |
| 12 | -624.426 | d12 | air |  |
| 13 | 35.434 | 2.93 | 1.91082 / 35.3 | element 8 |
| 14 | -266.163 | 2 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 33.105 | 3.37 | 1.6398 / 34.5 | element 9 |
| 17 | -79.195 | 1 | 2.001 / 29.1 | element 10 |
| 18 | 34.317 | 1 | air |  |
| 19 | 31.58 | 1 | 2.00069 / 25.5 | element 11 |
| 20 | 20.327 | 3.84 | 1.56732 / 42.8 | element 12 |
| 21 | -76.058 | 1.74 | air |  |
| 22 | -30.079 | 1 | 2.00069 / 25.5 | element 13 |
| 23 | -155.512 | d23 | air |  |
| 24 | -74.31 | 3.44 | 1.58313 / 59.4 | element 14, asphere |
| 25 | -34.273 | 0.2 | air | asphere |
| 26 | 39.846 | 1.3 | 1.85478 / 24.8 | element 15 |
| 27 | 34.988 | 8.87 | 1.497 / 81.5 | element 16 |
| 28 | -25.036 | d28 | air |  |
| 29 | 64.769 | 3.33 | 1.92286 / 18.9 | element 17 |
| 30 | 180.862 | 1.5 | 1.85026 / 32.3 | element 18 |
| 31 | 26.561 | d31 | air |  |
| 32 | -34.248 | 1.5 | 1.7725 / 49.6 | element 19 |
| 33 | 107.284 | 4.37 | 1.8081 / 22.8 | element 20 |
| 34 | -68.045 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -9.56903E-06 | 1.26358E-07 | 6.11715E-10 | -2.29266E-12 | 5.49746E-15 |
| 25 | 0 | 1.45787E-05 | 1.29156E-07 | 3.256E-10 | 1.99326E-12 | -9.32881E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.49 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.29 deg, position 1 | 18.82 | mm | 0.376 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 87.83 | mm | 0.351 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.18 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.84 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 280 | mm | 1.12 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.84 | mm | 0.263 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.42 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.63), `ih_2` (calculated 22.6384), `ih_3` (calculated
  22.5826): the printed height is that without distortion.
