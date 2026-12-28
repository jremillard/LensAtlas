# Zoom lens, 11 elements, 20.6 to 48.5 mm, f/4.1 to 5.88

- lens: US12625353B2/example-7
- source: US12625353B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 48.5
- f_number: 4.1 to 5.88
- half_field_deg: 46.39 to 24.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 11 elements and 2 aspheric surfaces. The focal length is 20.6 to 48.5 mm at f/4.1 to 5.88,
with a half field of 46.39 to 24.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4.1 | 46.39 | 26.05 | 1 | 2.72 |
| 2 | 31.11 | 5.2 | 34.93 | 13.88 | 2.05 | 13.84 |
| 3 | 48.5 | 5.88 | 24.22 | 1.7 | 6.67 | 21.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.299 | 1.5 | 1.755 / 52.3 | element 1 |
| 2 | 18.914 | 8.16 | air |  |
| 3 | -142.144 | 1.2 | 1.59282 / 68.6 | element 2 |
| 4 | 30.217 | 5.54 | air |  |
| 5 | 33.034 | 2.03 | 1.963 / 24.1 | element 3 |
| 6 | 50.217 | d6 | air |  |
| 7 | 3588.151 | 3.04 | 1.53775 / 74.7 | element 4 |
| 8 | -40.853 | 1.62 | air |  |
| 9 | 23.007 | 4.07 | 1.79952 / 42.2 | element 5 |
| 10 | -26.519 | 1.01 | 1.95375 / 32.3 | element 6 |
| 11 | 79.436 | 3.46 | air |  |
| 12 | infinity | 5.69 | air | stop |
| 13 | 28.102 | 1 | 1.8515 / 40.8 | element 7 |
| 14 | 11.348 | 4.25 | 1.59522 / 67.7 | element 8 |
| 15 | -45.381 | d15 | air |  |
| 16 | 41.052 | 0.8 | 1.51742 / 52.4 | element 9 |
| 17 | 15.294 | 6.27 | air |  |
| 18 | -51.838 | 2.1 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -1006.304 | d19 | air | asphere |
| 20 | -200 | 5.59 | 1.7725 / 49.6 | element 11 |
| 21 | -45.565 | 19.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -2.18376E-04 | 8.06571E-07 | -7.88304E-09 |
| 19 | 0 | -1.88281E-04 | 7.884E-07 | -4.74781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.41 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.39 deg, position 1 | 18.22 | mm | 0.364 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 31.11 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.41 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.93 deg, position 2 | 20.32 | mm | 0.406 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.41 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.22 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
