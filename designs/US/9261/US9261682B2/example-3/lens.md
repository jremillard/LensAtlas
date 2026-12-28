# Camera lens, 15 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-3
- source: US9261682B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 15 elements and 6 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.835 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.3067 | 6.287 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 58.3004 | 2.357 | 1.80518 / 25.42 | element 2 |
| 4 | 41.5439 | 1.972 | air |  |
| 5 | 42.9221 | 7.667 | 1.497 / 81.54 | element 3 |
| 6 | 300.3014 | 1.07 | air |  |
| 7 | 133.8679 | 5.45 | 1.91082 / 35.25 | element 4 |
| 8 | -52.817 | 1.6 | 1.697 / 48.52 | element 5 |
| 9 | 23.0332 | 2.938 | 1.92286 / 18.9 | element 6 |
| 10 | 29.6919 | 6.656 | air |  |
| 11 | -36.1478 | 1.5 | 1.83481 / 42.71 | element 7 |
| 12 | 139.4883 | 39.214 | air |  |
| 13 | infinity | 1.25 | air | stop |
| 14 | 25.3033 | 3.844 | 1.7725 / 49.6 | element 8 |
| 15 | 62.4416 | 3.67 | air |  |
| 16 | 22.6985 | 5.048 | 1.43875 / 94.93 | element 9 |
| 17 | -176.8538 | 0.15 | air |  |
| 18 | 318.8681 | 1.4 | 1.90366 / 31.32 | element 10 |
| 19 | 23.7626 | 1.958 | air |  |
| 20 | 21.4425 | 3.394 | 1.497 / 81.54 | element 11 |
| 21 | 54.1793 | 0.15 | air |  |
| 22 | 17.0527 | 4.14 | 1.58313 / 59.38 | element 12, asphere |
| 23 | -1542.0344 | 2 | air | asphere |
| 24 | -135.3978 | 1.2 | 1.7432 / 49.29 | element 13, asphere |
| 25 | 15.9244 | 5.476 | air | asphere |
| 26 | 206.7566 | 1.2 | 1.58313 / 59.38 | element 14, asphere |
| 27 | 34.7332 | 4.028 | air | asphere |
| 28 | 44.185 | 4.638 | 1.8061 / 40.88 | element 15 |
| 29 | -51.0153 | 28.038 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0.1748 | -1.5676E-05 | 8.9E-08 | -6.2366E-10 | 8.8579E-12 |
| 23 | 0 | 5.1798E-05 | 9.5847E-08 | 2.9579E-10 | 5.294E-12 |
| 24 | 0 | -1.0232E-05 | 2.218E-07 | -2.2239E-09 | 9.2648E-12 |
| 25 | -1.1692 | 7.5244E-06 | 3.2729E-07 | -5.0891E-09 | 3.2451E-11 |
| 26 | 0 | 2.1885E-05 | -6.5454E-08 | 0 | 0 |
| 27 | 2.2748 | 8.221E-06 | -8.2973E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.48 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.835 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
