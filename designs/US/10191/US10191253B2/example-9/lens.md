# Camera lens, 12 elements, 14.43 mm, f/1.28

- lens: US10191253B2/example-9
- source: US10191253B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.28
- half_field_deg: 41.49
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 14.43 mm
at f/1.28, with a half field of 41.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.036 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 18.798 | 3.57 | air |  |
| 3 | 31.519 | 1.5 | 1.437 / 95 | element 2 |
| 4 | 18.954 | 3.09 | air |  |
| 5 | 33.264 | 4.23 | 2.001 / 29.14 | element 3 |
| 6 | -654.148 | 1 | 1.57135 / 52.95 | element 4 |
| 7 | 14.026 | 9.91 | air |  |
| 8 | -16.426 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 36.552 | 5.68 | 1.72916 / 54.68 | element 6 |
| 10 | -27.504 | 0.41 | air |  |
| 11 | 921.803 | 4.77 | 2.001 / 29.14 | element 7 |
| 12 | -29.779 | 0.5 | air |  |
| 13 | 33.641 | 3.87 | 1.72916 / 54.68 | element 8 |
| 14 | 802.835 | 1.49 | air |  |
| 15 | infinity | 4.1 | air | stop |
| 16 | 128.134 | 1.2 | 1.88202 / 37.22 | element 9, asphere |
| 17 | 25.19 | 7.77 | air | asphere |
| 18 | 45.242 | 5.17 | 1.6935 / 53.21 | element 10, asphere |
| 19 | -30.726 | 2.1 | air | asphere |
| 20 | 180.235 | 1.5 | 1.85478 / 24.8 | element 11 |
| 21 | 24.427 | 7.24 | 1.497 / 81.61 | element 12 |
| 22 | -27.24 | 12.81 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -2.35489E-05 | 2.08977E-07 | -5.75192E-10 |
| 17 | 0 | -1.64225E-05 | 2.02401E-07 | -4.53593E-10 |
| 18 | 0 | -4.7662E-06 | 2.89813E-09 | 1.65972E-12 |
| 19 | 0 | 1.85762E-05 | -1.85673E-08 | -2.32249E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.49 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
