# Camera lens, 15 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-4
- source: US9261682B2
- example: Example 4, TABLE-US-00004 in text.md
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

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 15 elements and 4 aspheric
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
| 1 | 69.3745 | 6.7 | 1.48749 / 70.23 | element 1 |
| 2 | 785.6394 | 0.15 | air |  |
| 3 | 48.6755 | 2.3 | 1.90366 / 31.32 | element 2 |
| 4 | 34.6475 | 1.86 | air |  |
| 5 | 34.8467 | 9.88 | 1.43875 / 94.93 | element 3 |
| 6 | 1099.201 | 0.8 | air |  |
| 7 | 127.356 | 5.35 | 1.91082 / 35.25 | element 4 |
| 8 | -47.2895 | 1.6 | 1.734 / 51.47 | element 5 |
| 9 | 20.9985 | 3.05 | 1.92286 / 20.88 | element 6 |
| 10 | 29.4558 | 5.31 | air |  |
| 11 | -37.3953 | 1.5 | 1.834 / 37.16 | element 7 |
| 12 | 84.4109 | 38.742 | air |  |
| 13 | infinity | 1.25 | air | stop |
| 14 | 24.9309 | 4.5 | 1.744 / 44.78 | element 8 |
| 15 | 129.7204 | 0.15 | air |  |
| 16 | 21.1517 | 4.21 | 1.43875 / 94.93 | element 9 |
| 17 | 58.6483 | 1.4 | 1.90366 / 31.32 | element 10 |
| 18 | 16.9308 | 1.23 | air |  |
| 19 | 17.1435 | 4.54 | 1.497 / 81.54 | element 11 |
| 20 | 96.2764 | 0.15 | air |  |
| 21 | 22.1865 | 3.87 | 1.59201 / 67.02 | element 12, asphere |
| 22 | -161.5787 | 2 | air | asphere |
| 23 | -77.5338 | 1.2 | 1.72903 / 54.04 | element 13, asphere |
| 24 | 15.3397 | 5.824 | air | asphere |
| 25 | 138.5435 | 1.2 | 1.74077 / 27.79 | element 14 |
| 26 | 59.4845 | 4.044 | air |  |
| 27 | 59.3614 | 5.14 | 1.70154 / 41.24 | element 15 |
| 28 | -36.9207 | 30.495 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 1.2214 | -3.5419E-05 | -5.2461E-08 | -6.2408E-10 | 6.4572E-12 |
| 22 | 0 | 2.0286E-05 | 5.8252E-08 | -3.9011E-10 | 8.5884E-12 |
| 23 | 0 | -2.7251E-05 | 8.4374E-07 | -1.2333E-08 | 6.9429E-11 |
| 24 | -1.5489 | -1.2515E-06 | 8.8028E-07 | -1.5441E-08 | 1.015E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 33.93 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.835 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
