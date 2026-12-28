# Zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.8 to 4.23

- lens: US7085071B2/data-5
- source: US7085071B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.002 to 14.6
- f_number: 2.8 to 4.23
- half_field_deg: 32.5 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 8 elements and 6 aspheric
surfaces. The focal length is 5.002 to 14.6 mm at f/2.8 to 4.23, with a half field of 32.5 to 11.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00181 | 2.8024 | 32.5 | 1.49907 | 8.73759 | 5.63898 | 3.4364 | 1.30034 |
| 2 | 8.69975 | 3.3822 | 18.8 | 6.02482 | 4.20686 | 3.47797 | 5.66793 | 1.23043 |
| 3 | 14.59999 | 4.2297 | 11.5 | 9.3364 | 0.90027 | 1.00063 | 8.50206 | 0.87307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.4438 | 10.8003 | 1.84666 / 23.78 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.284 | 2.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 117.8804 | d4 | air |  |
| 5 | -12.4847 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 4.8207 | 0.7 | air | asphere |
| 7 | 7.6884 | 1.8 | 1.7847 / 26.29 | element 4 |
| 8 | -39.0595 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.1567 | 2.5 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -21.6861 | 0.15 | air | asphere |
| 12 | 5.7511 | 1.9998 | 1.58913 / 61.14 | element 6 |
| 13 | infinity | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 3.5102 | d14 | air |  |
| 15 | 7.4387 | 2 | 1.618 / 63.33 | element 8 |
| 16 | 83.3687 | d16 | air |  |
| 17 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.6571E-04 | -3.5976E-06 | 2.1295E-08 |
| 3 | 0 | -3.1013E-04 | -8.1037E-08 | -1.0469E-08 |
| 5 | 0 | 5.3799E-04 | -4.0307E-06 | -3.6862E-07 |
| 6 | 0 | -6.5914E-04 | -1.9883E-06 | -3.4368E-06 |
| 10 | 0 | -4.7066E-04 | 4.5364E-06 | -4.8564E-06 |
| 11 | 0 | -2.994E-04 | 2.4034E-06 | -4.5396E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00181 | mm | 0.02 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.5 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.69975 | mm | 0.0348 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.59999 | mm | 0.0584 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.5 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
