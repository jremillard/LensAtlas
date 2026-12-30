# Zoom lens, 21 elements, 71.4 to 196 mm, f/2.9

- lens: US8730584B2/example-2
- source: US8730584B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.9
- half_field_deg: 17.09 to 6.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with same and method for variable magnification using variable magnification
optical system". It has 21 elements with spherical surfaces only. The focal length is 71.4 to 196 mm
at f/2.9, with a half field of 17.09 to 6.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d22 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.9 | 17.086 | 2 | 24.33 | 4.668 | 21.95 | 63.539256 |
| 2 | 135 | 2.9 | 8.942 | 25.437 | 12.566 | 10.865 | 4.08 | 63.53922 |
| 3 | 196 | 2.9 | 6.142 | 33.995 | 2 | 14.953 | 2 | 63.538961 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.942 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 74.8515 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | 499.1083 | 0.1 | air |  |
| 4 | 86.7613 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | 437.0393 | 0.1 | air |  |
| 6 | 84.2569 | 7 | 1.49782 / 82.52 | element 4 |
| 7 | 938.7139 | d7 | air |  |
| 8 | 384.1157 | 2 | 1.8061 / 40.94 | element 5 |
| 9 | 35.6165 | 9.6847 | air |  |
| 10 | -131.1744 | 2 | 1.48749 / 70.41 | element 6 |
| 11 | 42.3484 | 4.5 | 1.84666 / 23.78 | element 7 |
| 12 | 163.1687 | 5.0588 | air |  |
| 13 | -53.5772 | 4 | 1.808095 / 22.76 | element 8 |
| 14 | -32.5969 | 2 | 1.834807 / 42.72 | element 9 |
| 15 | -234.9579 | d15 | air |  |
| 16 | 510.9139 | 2 | 1.85026 / 32.35 | element 10 |
| 17 | 86.7071 | 7 | 1.603001 / 65.46 | element 11 |
| 18 | -83.2647 | 0.1 | air |  |
| 19 | 103.7337 | 6 | 1.603001 / 65.46 | element 12 |
| 20 | -116.856 | d20 | air |  |
| 21 | -103.1415 | 2.5 | 1.834807 / 42.72 | element 13 |
| 22 | -342.0133 | d22 | air |  |
| 23 | 58.8589 | 7 | 1.834807 / 42.72 | element 14 |
| 24 | -140.2358 | 2 | 1.84666 / 23.78 | element 15 |
| 25 | 198.9539 | 3 | air |  |
| 26 | infinity | 20 | air | stop |
| 27 | -183.3956 | 4 | 1.84666 / 23.78 | element 16 |
| 28 | -45.0249 | 2 | 1.667551 / 41.96 | element 17 |
| 29 | 57.8421 | 5 | air |  |
| 30 | 383.356 | 2 | 1.719995 / 50.23 | element 18 |
| 31 | 39.1251 | 7 | 1.49782 / 82.52 | element 19 |
| 32 | -82.1158 | 0.1 | air |  |
| 33 | 45.2987 | 7 | 1.49782 / 82.52 | element 20 |
| 34 | -153.4974 | 7.5493 | air |  |
| 35 | -47.9028 | 2 | 1.85026 / 32.35 | element 21 |
| 36 | -82.5403 | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 63.53948 | mm | 0.254 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.53948 | mm | 0.254 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.53948 | mm | 0.254 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
