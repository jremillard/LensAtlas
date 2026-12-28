# Zoom lens, 21 elements, 28 to 220 mm, f/4.12 to 6.49

- lens: US11156811B2/example-5
- source: US11156811B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 220
- f_number: 4.12 to 6.49
- half_field_deg: 34.16 to 5.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 2 aspheric surfaces. The focal length is 28 to 220 mm at f/4.12 to 6.49, with a half
field of 34.16 to 5.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 | d29 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 4.12 | 34.16 | 1.09 | 23.9 | 3.36 | 11.36 | 7.3 | 8.43 | 11.2 |
| 2 | 70 | 5.4 | 17.18 | 27.25 | 12.01 | 3.25 | 5.48 | 5.43 | 13.83 | 28.85 |
| 3 | 220 | 6.49 | 5.62 | 63.65 | 2.84 | 1 | 1 | 1.5 | 25.68 | 39.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.913 | 2 | 1.90366 / 31.3 | element 1 |
| 2 | 70.021 | 6.89 | 1.497 / 81.5 | element 2 |
| 3 | 575.047 | 0.15 | air |  |
| 4 | 70.651 | 6.6 | 1.497 / 81.5 | element 3 |
| 5 | 843.74 | d5 | air |  |
| 6 | 8705.783 | 1.5 | 1.8515 / 40.8 | element 4 |
| 7 | 26.703 | 4.09 | air |  |
| 8 | -100.451 | 1.4 | 1.53775 / 74.7 | element 5 |
| 9 | 29.309 | 3.67 | 1.89286 / 20.4 | element 6 |
| 10 | 582.228 | 1.45 | air |  |
| 11 | -52.899 | 1.2 | 1.83481 / 42.7 | element 7 |
| 12 | 236.369 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 37.292 | 3.13 | 1.58144 / 40.8 | element 8 |
| 15 | -91.96 | 0.2 | air |  |
| 16 | 29.474 | 4.52 | 1.60342 / 38 | element 9 |
| 17 | -74.475 | 1 | 1.95375 / 32.3 | element 10 |
| 18 | 36.941 | 1.17 | air |  |
| 19 | 43.325 | 1 | 2.001 / 29.1 | element 11 |
| 20 | 22.233 | 3.81 | 1.717 / 47.9 | element 12 |
| 21 | -84.57 | d21 | air |  |
| 22 | -25.413 | 3.04 | 1.9165 / 31.6 | element 13 |
| 23 | -14.05 | 1 | 1.801 / 35 | element 14 |
| 24 | -103.258 | d24 | air |  |
| 25 | 47.545 | 4.96 | 1.58313 / 59.4 | element 15, asphere |
| 26 | -40.36 | 1.21 | air | asphere |
| 27 | 250.856 | 1.5 | 1.85478 / 24.8 | element 16 |
| 28 | 55.271 | 9.97 | 1.43875 / 94.7 | element 17 |
| 29 | -25.459 | d29 | air |  |
| 30 | 280.001 | 3.49 | 2.00069 / 25.5 | element 18 |
| 31 | -44.623 | 1.35 | 1.8919 / 37.1 | element 19 |
| 32 | 35.472 | d32 | air |  |
| 33 | -27.708 | 1.5 | 1.9165 / 31.6 | element 20 |
| 34 | 200.098 | 6.32 | 1.89286 / 20.4 | element 21 |
| 35 | -44.441 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -2.52096E-06 | 5.38839E-08 | 6.58401E-11 | -8.44353E-14 | 4.00412E-15 |
| 26 | 0 | 2.22129E-05 | 5.42206E-08 | 1.23891E-10 | -3.37779E-13 | 5.84579E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.16 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.85 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.18 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.65 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.62 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.9671), `ih_2` (calculated 22.2277), `ih_3` (calculated
  22.6545): the printed height is that without distortion.
