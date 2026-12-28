# Zoom lens, 11 elements, 6.29 to 80 mm, f/3.48 to 6.09

- lens: US8437090B2/example-4
- source: US8437090B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.29 to 80
- f_number: 3.48 to 6.09
- half_field_deg: 32.02 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 6.29 to 80 mm
at f/3.48 to 6.09, with a half field of 32.02 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.29 | 3.48 | 32.02 | 1.14 | 15.48 | 1 | 3.69 | 8.32 |
| 2 | 25.29 | 4.85 | 8.73 | 13.69 | 3.43 | 2.11 | 1.5 | 16.49 |
| 3 | 80 | 6.09 | 2.72 | 23.74 | 0.5 | 1.82 | 21.63 | 5.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.137 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 26.751 | 2 | 1.497 / 81.5 | element 2 |
| 3 | 316.073 | 0.2 | air |  |
| 4 | 25.509 | 1.8 | 1.6968 / 55.5 | element 3 |
| 5 | 138.29 | d5 | air |  |
| 6 | -45.848 | 0.9 | 1.85135 / 40.1 | element 4 |
| 7 | 6.967 | 1.51 | air | asphere |
| 8 | -26.682 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 19.054 | 0.2 | air |  |
| 10 | 10.997 | 1.2 | 1.94595 / 18 | element 6 |
| 11 | 64.566 | d11 | air |  |
| 12 | 7.931 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -49.743 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 15.005 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.889 | 0.42 | air |  |
| 17 | 28.965 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -11.148 | d18 | air |  |
| 19 | -18.255 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 31.033 | d20 | air |  |
| 21 | 14.715 | 1.8 | 1.6968 / 55.5 | element 11 |
| 22 | 95.464 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.6926 | 7.35961E-04 | 4.02138E-06 | 4.27135E-07 | -1.8216E-08 |
| 12 | -1.35343 | 5.7048E-05 | 3.68881E-06 | 3.75286E-06 | -2.39096E-07 |
| 13 | -155.159 | -4.68124E-05 | 1.55281E-05 | 2.92922E-06 | -2.03532E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.25 | mm | 0.037 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.02 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 25.29 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.42 | mm | 0.0697 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.73 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.13 | mm | 0.04 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.72 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
