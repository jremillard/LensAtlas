# Zoom lens, 14 elements, 3.47 to 11.96 mm, f/1.85 to 2.49

- lens: US8526121B2/example-3
- source: US8526121B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.47 to 11.96
- f_number: 1.85 to 2.49
- half_field_deg: 41.12 to 14.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 3.47 to 11.96 mm at
f/1.85 to 2.49, with a half field of 41.12 to 14.22 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.47 | 1.85 | 41.12 | 0.5 | 33.15 | 20.88 | 7.65 | 9 |
| 2 | 25.36 | 3.07 | 6.81 | 23.11 | 4.73 | 8.3 | 18.73 | 16.31 |
| 3 | 67.78 | 3.5 | 2.56 | 31.17 | 2.48 | 2.35 | 22.7 | 12.48 |
| 4 | 41.98 | 3.33 | 4.13 | 28.02 | 2.87 | 5.4 | 18.42 | 16.47 |
| 5 | 11.96 | 2.49 | 14.22 | 12.35 | 14.2 | 10.92 | 23.91 | 9.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -994.625 | 1.35 | 1.85997 / 32.6 | element 1 |
| 2 | 33.776 | 3.53 | air |  |
| 3 | 191.93 | 2.56 | 1.81382 / 45.4 | element 2 |
| 4 | -361.868 | 0.18 | air |  |
| 5 | 36.909 | 1.35 | 1.90824 / 26.3 | element 3 |
| 6 | 30.666 | 4.21 | 1.55001 / 64.1 | element 4 |
| 7 | -127.659 | 0.18 | air |  |
| 8 | 42.705 | 3.08 | 1.74733 / 52.2 | element 5 |
| 9 | -182.732 | d9 | air |  |
| 10 | 349.261 | 0.7 | 1.88299 / 40.8 | element 6 |
| 11 | 7.885 | 3.23 | air |  |
| 12 | -26.984 | 0.6 | 1.92286 / 18.9 | element 7 |
| 13 | -110.745 | 1.16 | air |  |
| 14 | -16.571 | 0.6 | 1.88227 / 40.8 | element 8 |
| 15 | -1925.456 | 0.23 | air |  |
| 16 | 36.337 | 2.04 | 1.92286 / 18.9 | element 9 |
| 17 | -22.749 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 12.991 | 3.57 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -700.184 | 5.32 | air |  |
| 21 | 27.478 | 0.6 | 1.84666 / 23.9 | element 11 |
| 22 | 11.227 | 0.66 | air |  |
| 23 | 17.366 | 2.37 | 1.58313 / 59.4 | element 12, asphere |
| 24 | -500 | d24 | air |  |
| 25 | 13.925 | 3.3 | 1.48749 / 70.4 | element 13 |
| 26 | -22.518 | 1.1 | 1.84666 / 23.9 | element 14 |
| 27 | -62.367 | d27 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.609674 | -7.30919E-05 | -3.9876E-07 | -4.94478E-09 |
| 23 | 1.60236 | -6.13804E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.47 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.12 deg, position 1 | 3.03 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 25.36 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.81 deg, position 2 | 3.03 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.78 | mm | 0.271 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.56 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 41.98 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.13 deg, position 4 | 3.03 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 11.96 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 14.22 deg, position 5 | 3.03 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.60567): the printed height is that without distortion.
