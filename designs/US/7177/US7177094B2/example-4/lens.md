# Zoom lens, 9 elements, 6.01 to 14.495 mm, f/2.82 to 4.34

- lens: US7177094B2/example-4
- source: US7177094B2
- example: Example 4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.01 to 14.495
- f_number: 2.82 to 4.34
- half_field_deg: 32.6 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.01 to 14.495 mm at
f/2.82 to 4.34, with a half field of 32.6 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.01024 | 2.8184 | 32.6 | 14.61596 | 1.39873 | 5.91073 |
| 2 | 9.33049 | 3.5212 | 21.6 | 7.52861 | 7.9116 | 6.48903 |
| 3 | 14.4949 | 4.3375 | 13.9 | 1.49916 | 7.03236 | 13.39408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3735 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 8.8056 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 91.508 | 0.9 | 1.8061 / 40.92 | element 2 |
| 6 | 6.494 | 0.14 | air | asphere |
| 7 | 7.2843 | 2.2 | 1.74 / 28.3 | element 3 |
| 8 | 146.5397 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.1758 | 2.5 | 1.7432 / 49.34 | element 4, asphere |
| 11 | 9 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 4.6154 | 0.93 | air |  |
| 13 | 17.8685 | 1.5 | 1.72916 / 54.68 | element 6 |
| 14 | -34.0913 | d14 | air |  |
| 15 | 10.188 | 1.96 | 1.7725 / 49.6 | element 7 |
| 16 | -50 | 0.7 | 1.6727 / 32.1 | element 8 |
| 17 | 10.2079 | d17 | air |  |
| 18 | 23.9392 | 1.8 | 1.58313 / 59.38 | element 9, asphere |
| 19 | -44.7453 | 0.66 | air |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.3599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.8088E-04 | 2.6396E-06 | -4.8363E-07 | 9.0705E-09 |
| 10 | 0 | -3.1977E-04 | -2.1006E-06 | -7.1881E-07 | 0 |
| 18 | 0 | -2.6755E-04 | 3.6472E-06 | -2.1043E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01024 | mm | 0.024 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.33049 | mm | 0.0373 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.6 deg, position 2 | 3.65 | mm | 0.073 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 14.4949 | mm | 0.058 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
