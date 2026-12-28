# Zoom lens, 10 elements, 12.241 to 48.979 mm, f/3.57 to 6.43

- lens: US8711489B2/example-1-4
- source: US8711489B2
- example: Numerical Example 1-4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.241 to 48.979
- f_number: 3.57 to 6.43
- half_field_deg: 45 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 10 elements and 7 aspheric
surfaces. The focal length is 12.241 to 48.979 mm at f/3.57 to 6.43, with a half field of 45 to
12.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 12.241 | 3.57 | 45 | 5.7 | 30.2393 | 2 | 11.1446 |
| 2 | 24.485 | 5.91 | 24.01 | 6.5 | 13.6393 | 4.5383 | 24.4063 |
| 3 | 48.979 | 6.43 | 12.23 | 5.2883 | 1.3 | 14.8313 | 27.6642 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.6738 | 1.6 | 1.804 / 46.57 | element 1 |
| 2 | 16.0249 | 6.69 | air |  |
| 3 | 150 | 1.5 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 16.4876 | 4.2 | air | asphere |
| 5 | 27.0347 | 3.5 | 1.84666 / 23.78 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | -28.3216 | 0.8 | 1.7725 / 49.6 | element 4 |
| 8 | -200 | d8 | air |  |
| 9 | 15.7232 | 3 | 1.744 / 44.78 | element 5, asphere |
| 10 | -490.3068 | 1.5 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 16.336 | 3.82 | 1.497 / 81.54 | element 6 |
| 13 | -23.2523 | 0.8 | 1.91082 / 35.25 | element 7 |
| 14 | 12.1999 | 0.49 | air |  |
| 15 | 12.0007 | 3.15 | 1.497 / 81.54 | element 8, asphere |
| 16 | -17.4719 | d16 | air | asphere |
| 17 | -444.8035 | 0.8 | 1.6935 / 53.21 | element 9, asphere |
| 18 | 17.5046 | d18 | air | asphere |
| 19 | -145.7109 | 2.25 | 1.92286 / 18.9 | element 10 |
| 20 | -36.6904 | 10.5 | air |  |
| 21 | infinity | 4.08 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -679.7185 | 6.7199E-05 | -3.9402E-07 | 5.5522E-10 | 4.5495E-12 | -1.5151E-14 |
| 4 | -4.9637 | 1.4532E-04 | -7.1863E-07 | -1.1122E-09 | 2.7613E-11 | -8.858E-14 |
| 9 | 0 | -6.9472E-06 | 8.8043E-08 | -3.7014E-09 | 2.881E-11 | 0 |
| 15 | 1.6031 | -2.476E-04 | -8.2791E-07 | -1.4252E-07 | 5.7952E-09 | -1.0305E-10 |
| 16 | -3.625 | -5.7091E-05 | 5.7708E-07 | -9.7804E-08 | 4.4932E-09 | -7.3015E-11 |
| 17 | 766.4831 | 1.0404E-04 | -1.1629E-05 | 8.0316E-07 | -2.5502E-08 | 2.6928E-10 |
| 18 | 4.255 | 3.8276E-05 | -1.4085E-05 | 8.4925E-07 | -2.6804E-08 | 2.7703E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.241 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.93 | mm | 0.0557 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.0 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.485 | mm | 0.0979 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.93 | mm | 0.0557 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.979 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.93 | mm | 0.0557 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
