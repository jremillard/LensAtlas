# Lens with several focus positions, 17 elements, 24.54 to 24.62 mm, f/1.45

- lens: US11036044B2/embodiment-5
- source: US11036044B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: lens with several focus positions
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.54 to 24.62
- f_number: 1.45
- half_field_deg: 41.4 to 41.31
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Lens system, lens
apparatus, adapter apparatus, and image pickup apparatus". It has 17 elements and 2 aspheric
surfaces. The focal length is 24.54 to 24.62 mm at f/1.45, with a half field of 41.4 to 41.31
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d26 | d29 | d31 |
|---|---|---|---|---|---|---|
| 1 | 24.54 | 1.45 | 41.4 | 8.92 | 4.44 | 13.33 |
| 2 | 24.46 | 1.44 | 41.5 | 5.82 | 7.54 | 13.32 |
| 3 | 24.62 | 1.45 | 41.31 | 11.74 | 1.62 | 13.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.88 | 2.99 | 1.83481 / 42.7 | element 1 |
| 2 | 27.026 | 8.34 | air |  |
| 3 | 71.747 | 3 | 1.58313 / 59.4 | element 2 |
| 4 | 25.706 | 6.93 | air | asphere |
| 5 | 92.706 | 4.95 | 1.883 / 40.8 | element 3 |
| 6 | -127.713 | 0.7 | air |  |
| 7 | -97.467 | 2.5 | 1.497 / 81.5 | element 4 |
| 8 | 39.023 | 5.83 | 1.83481 / 42.7 | element 5 |
| 9 | -1070.546 | 3.79 | air |  |
| 10 | 46.333 | 5.98 | 1.83481 / 42.7 | element 6 |
| 11 | -47.248 | 1.9 | 1.54814 / 45.8 | element 7 |
| 12 | 21.482 | 5.07 | air |  |
| 13 | -53.687 | 1.4 | 1.65412 / 39.7 | element 8 |
| 14 | 197.561 | 0.15 | air |  |
| 15 | 29.239 | 6.73 | 1.43387 / 95.1 | element 9 |
| 16 | -44.333 | 2.59 | air |  |
| 17 | infinity | 7.21 | air | stop |
| 18 | -17.904 | 3.78 | 1.60311 / 60.6 | element 10 |
| 19 | -15.383 | 2.15 | 1.80518 / 25.4 | element 11 |
| 20 | -48.206 | 0.25 | air |  |
| 21 | 97.922 | 8.54 | 1.618 / 63.3 | element 12 |
| 22 | -29.308 | 0.25 | air |  |
| 23 | -162.434 | 5.28 | 1.804 / 46.6 | element 13, asphere |
| 24 | -36.488 | 2.77 | air |  |
| 25 | 90.313 | 2.54 | 1.84666 / 23.8 | element 14 |
| 26 | 114.916 | d26 | air |  |
| 27 | -2328.457 | 1.5 | 1.7725 / 49.6 | element 15 |
| 28 | 74.461 | 7.03 | 1.48749 / 70.2 | element 16 |
| 29 | -94.128 | d29 | air |  |
| 30 | -111.186 | 1.5 | 1.883 / 40.8 | element 17 |
| 31 | -438.335 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.5766E-06 | -9.40593E-09 | 5.84881E-12 | -3.17028E-14 |
| 23 | 0 | -1.09975E-05 | -1.48146E-09 | -9.36205E-12 | -5.31145E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.54 | mm | 0.0982 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.33 | mm | 0.0533 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.4 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.46 | mm | 0.0978 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.32 | mm | 0.0533 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.5 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.62 | mm | 0.0985 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.31 | mm | 0.0532 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 41.31 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
