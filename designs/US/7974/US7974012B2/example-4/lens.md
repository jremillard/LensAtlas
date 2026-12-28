# Zoom lens, 17 elements, 18.4 to 131.2 mm, f/3.7 to 5.8

- lens: US7974012B2/example-4
- source: US7974012B2
- example: Example 4, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 131.2
- f_number: 3.7 to 5.8
- half_field_deg: 38.7 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 17 elements and 3 aspheric
surfaces. The focal length is 18.4 to 131.2 mm at f/3.7 to 5.8, with a half field of 38.7 to 6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.7 | 38.7 | 1.749 | 18.616 | 2.2 | 4.813 | 39.272704 |
| 2 | 56.3 | 5.1 | 13.7 | 24.474 | 6.547 | 5.386 | 1.627 | 60.152725 |
| 3 | 131.2 | 5.8 | 6 | 39.858 | 0.5 | 6.213 | 0.8 | 77.219202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.1569 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 58.9628 | 6.8193 | 1.603576 / 65.36 | element 2 |
| 3 | 134933.23 | 0.1 | air |  |
| 4 | 46.6226 | 4.415 | 1.65616 / 58.17 | element 3 |
| 5 | 126.2737 | d5 | air |  |
| 6 | 79.1072 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 65 | 1.25 | 1.833557 / 41.28 | element 5 |
| 8 | 12.4412 | 6.3645 | air |  |
| 9 | -30.7007 | 1 | 1.832041 / 37.3 | element 6 |
| 10 | 37.1726 | 0.5656 | air |  |
| 11 | 28.6372 | 5.0654 | 1.851566 / 21.89 | element 7 |
| 12 | -27.5478 | 0.8229 | air |  |
| 13 | -19.8405 | 1.0028 | 1.833884 / 42.62 | element 8 |
| 14 | -83.9641 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 33.4879 | 1.75 | 1.84666 / 23.78 | element 9 |
| 17 | 19.6805 | 4.1226 | 1.52035 / 69.81 | element 10 |
| 18 | -30.3359 | 0.2 | air |  |
| 19 | 24.3031 | 2.5692 | 1.498 / 82.5 | element 11 |
| 20 | -507.4183 | d20 | air |  |
| 21 | -63.2689 | 1.06 | 1.834032 / 42.51 | element 12, asphere |
| 22 | 21.8379 | 2.3208 | 1.846 / 23.8 | element 13 |
| 23 | 90.2702 | 4.6 | air |  |
| 24 | -15.3335 | 1 | 1.729157 / 54.66 | element 14 |
| 25 | -27.1645 | d25 | air |  |
| 26 | 97.9379 | 5.6102 | 1.536981 / 63.18 | element 15 |
| 27 | -16.726 | 0.2 | air | asphere |
| 28 | 54.2066 | 6.4592 | 1.513811 / 64.41 | element 16 |
| 29 | -15.961 | 1.4 | 1.837905 / 35.86 | element 17 |
| 30 | -160 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 23.8303 | 9.1184E-06 | -6.693E-08 | 1.7454E-10 | -5.5637E-13 |
| 21 | -1.4549 | 4.7252E-06 | -8.6183E-09 | 0 | 0 |
| 27 | -0.6412 | -4.6711E-07 | -1.2786E-09 | -1.1055E-10 | -8.7833E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.272 | mm | 0.157 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.15 | mm | 0.241 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 131.2 | mm | 0.525 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.217 | mm | 0.309 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
