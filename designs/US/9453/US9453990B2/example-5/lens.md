# Zoom lens, 13 elements, 5.09 to 78 mm, f/3.36 to 6.18

- lens: US9453990B2/example-5
- source: US9453990B2
- example: Example 5, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 78
- f_number: 3.36 to 6.18
- half_field_deg: 33.8 to 2.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.09 to 78 mm at f/3.36
to 6.18, with a half field of 33.8 to 2.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.36 | 33.8 | 0.45 | 7.05 | 14.58 | 2.48 | 6.54 | 7.05 |
| 2 | 20.73 | 4.63 | 10.59 | 10.25 | 1.12 | 4.31 | 12.75 | 2.88 | 10.71 |
| 3 | 78 | 6.18 | 2.84 | 18.2 | 0.7 | 0.35 | 16.71 | 11.35 | 2.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.863 | 0.85 | 1.90798 / 25.6 | element 1 |
| 2 | 19.825 | 4.1 | 1.49700 / 81.5 | element 2 |
| 3 | 186.233 | 0.05 | air |  |
| 4 | 22.087 | 2.15 | 1.77250 / 49.6 | element 3 |
| 5 | 128.649 | d5 | air |  |
| 6 | 146.331 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 7.003 | 3.8 | air | asphere |
| 8 | -12.046 | 0.4 | 1.88300 / 40.8 | element 5 |
| 9 | 41.033 | 0.15 | air |  |
| 10 | 22.994 | 1.75 | 1.95906 / 17.5 | element 6 |
| 11 | -31.289 | d11 | air |  |
| 12 | infinity | 8.5 | 1.80610 / 33.3 | prism, filter or cover glass |
| 13 | infinity | 1 | air |  |
| 14 | -12.019 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -19.774 | d15 | air |  |
| 16 | 8.155 | 1.9 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -72.093 | 0.8 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 10.647 | 0.6 | 1.93967 / 23.1 | element 9 |
| 20 | 7.969 | 1.4 | air |  |
| 21 | 61.797 | 2.7 | 1.58313 / 59.4 | element 10, asphere |
| 22 | -6.235 | 0.5 | 1.83481 / 42.7 | element 11 |
| 23 | -15.519 | d23 | air |  |
| 24 | -35.736 | 0.5 | 1.53172 / 48.8 | element 12 |
| 25 | 32.997 | d25 | air |  |
| 26 | 15.263 | 2.1 | 1.48749 / 70.2 | element 13 |
| 27 | -35.938 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 29 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.196362 | -8.26678E-05 | -4.26762E-06 | 1.2523E-07 | -3.66704E-09 |
| 16 | -0.450739 | 7.59534E-05 | -1.46153E-06 | 5.28809E-08 | 6.36279E-15 |
| 17 | -75.9766 | 1.12454E-04 | -5.89864E-06 | 1.80039E-07 | -4.1269E-09 |
| 21 | -28.2583 | -1.09884E-04 | -6.24161E-06 | -2.01055E-07 | -3.18092E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.1 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20.73 | mm | 0.0829 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.1 | mm | 0.0104 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.59 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.1 | mm | 0.039 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.84 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
