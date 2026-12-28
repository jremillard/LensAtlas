# Zoom lens, 9 elements, 5.003 to 14.599 mm, f/2.79 to 3.67

- lens: US7085071B2/data-7
- source: US7085071B2
- example: Numerical Data 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.003 to 14.599
- f_number: 2.79 to 3.67
- half_field_deg: 32.8 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 9 elements and 6 aspheric
surfaces. The focal length is 5.003 to 14.599 mm at f/2.79 to 3.67, with a half field of 32.8 to
11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00327 | 2.7874 | 32.8 | 0.89789 | 7.02554 | 7.60185 | 1.1991 | 4.85516 |
| 2 | 8.70141 | 2.9911 | 19.7 | 4.73864 | 3.18395 | 5.48916 | 3.70255 | 4.4672 |
| 3 | 14.59861 | 3.672 | 11.7 | 6.92497 | 0.99855 | 0.99961 | 11.15676 | 1.4997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.5531 | 11.4994 | 1.74 / 28.3 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 8.2326 | 3 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 1360.9007 | d4 | air |  |
| 5 | -17.3683 | 0.9 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 4.0794 | 1.2997 | air | asphere |
| 7 | 7.9053 | 1.1 | 1.84666 / 23.78 | element 4 |
| 8 | 12.2166 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 12.2928 | 1 | 1.48749 / 70.23 | element 5 |
| 11 | 164.2683 | d11 | air |  |
| 12 | 44.1794 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 10.0024 | 2.2995 | 1.6935 / 53.21 | element 7 |
| 14 | -13.4933 | d14 | air | asphere |
| 15 | 6.8596 | 2.3 | 1.58313 / 59.38 | element 8, asphere |
| 16 | 40 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 13.8516 | d17 | air |  |
| 18 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.2457E-04 | -2.3766E-06 | 9.653E-09 |
| 3 | 0 | -3.1994E-04 | -1.3962E-06 | -2.3846E-08 |
| 5 | 0 | 1.7113E-03 | -5.7828E-05 | 1.0238E-06 |
| 6 | 0 | 6.9964E-04 | 2.266E-06 | -6.1362E-06 |
| 14 | 0 | -1.4803E-04 | 4.4265E-06 | 2.5493E-08 |
| 15 | 0 | -4.1739E-04 | 4.7964E-06 | -1.0438E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00327 | mm | 0.02 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.8 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.70141 | mm | 0.0348 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.7 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 14.59861 | mm | 0.0584 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.7 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
