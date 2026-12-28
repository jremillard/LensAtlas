# Camera lens, 15 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-5
- source: US9261682B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 15 elements and 5 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.78 degrees.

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
- Half field: 14.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.0042 | 3 | 2.00069 / 25.46 | element 1 |
| 2 | 70.9827 | 7.1 | 1.497 / 81.54 | element 2 |
| 3 | -380.7077 | 0.15 | air |  |
| 4 | 57.857 | 6.4 | 1.497 / 81.54 | element 3 |
| 5 | 430.3072 | 1.159 | air |  |
| 6 | 195.2492 | 4.6 | 2.001 / 29.13 | element 4 |
| 7 | -53.3154 | 1.6 | 1.70154 / 41.24 | element 5 |
| 8 | 25.5454 | 2.7 | 1.92286 / 18.9 | element 6 |
| 9 | 33.9351 | 5.37 | air |  |
| 10 | -40.0762 | 1.5 | 1.8061 / 40.92 | element 7 |
| 11 | 71.8286 | 42.677 | air |  |
| 12 | infinity | 1.25 | air | stop |
| 13 | 23.9404 | 4.94 | 1.73077 / 40.5 | element 8 |
| 14 | 82.8711 | 0.58 | air |  |
| 15 | 23.2683 | 5 | 1.497 / 81.54 | element 9 |
| 16 | 152.1455 | 1.4 | 1.90366 / 31.32 | element 10 |
| 17 | 17.4316 | 1.22 | air |  |
| 18 | 17.2959 | 5.35 | 1.497 / 81.54 | element 11 |
| 19 | 243.7126 | 0.15 | air |  |
| 20 | 21.5646 | 4 | 1.58313 / 59.38 | element 12, asphere |
| 21 | -441.2009 | 1.743 | air | asphere |
| 22 | -112.2889 | 1.2 | 1.72903 / 54.04 | element 13 |
| 23 | 17.4561 | 4.86 | air | asphere |
| 24 | 49.0253 | 1.2 | 1.6393 / 44.87 | element 14, asphere |
| 25 | 24.3386 | 2.608 | air | asphere |
| 26 | 44.0591 | 5.1 | 1.762 / 40.1 | element 15 |
| 27 | -55.1131 | 31.586 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0.4266 | -2.9932E-05 | -1.1345E-07 | -5.3515E-10 |
| 21 | 0 | 1.5155E-05 | -8.0327E-08 | 7.3673E-11 |
| 23 | -1.0346 | 1.2152E-05 | -2.2375E-08 | -1.6219E-11 |
| 24 | 0 | -3.3317E-07 | 0 | 0 |
| 25 | -0.9997 | -2.8738E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.02 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.775 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
