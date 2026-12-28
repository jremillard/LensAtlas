# Camera lens, 13 elements, 24.59 mm, f/1.29

- lens: US10191253B2/example-6
- source: US10191253B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.59
- f_number: 1.29
- half_field_deg: 25.82
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 24.59 mm
at f/1.29, with a half field of 25.82 degrees.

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
- Half field: 25.815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1822.498 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 24.046 | 4.33 | air |  |
| 3 | 104.293 | 1.2 | 1.497 / 81.61 | element 2, asphere |
| 4 | 85.426 | 0.4 | air | asphere |
| 5 | 33.165 | 6.73 | 2.00069 / 25.46 | element 3 |
| 6 | -41.379 | 1.2 | 1.58144 / 40.75 | element 4 |
| 7 | 21.826 | 6.38 | air |  |
| 8 | -26.782 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 25.731 | 7.42 | 1.6968 / 55.53 | element 6 |
| 10 | -36.641 | 0.2 | air |  |
| 11 | 52.705 | 5.13 | 1.72916 / 54.68 | element 7 |
| 12 | -51.343 | 0.2 | air |  |
| 13 | 46.341 | 3.42 | 1.43875 / 94.93 | element 8 |
| 14 | -290.158 | 0.6 | air |  |
| 15 | infinity | 3.4 | air | stop |
| 16 | 70.509 | 1.2 | 1.7432 / 49.34 | element 9, asphere |
| 17 | 24.442 | 12.53 | air | asphere |
| 18 | 466.56 | 3.82 | 1.72916 / 54.68 | element 10 |
| 19 | -36.184 | 0.2 | air |  |
| 20 | 22.789 | 5.31 | 2.001 / 29.13 | element 11 |
| 21 | -224.725 | 1.2 | 1.85478 / 24.8 | element 12 |
| 22 | 16.31 | 2.53 | air |  |
| 23 | 40.941 | 1.79 | 1.72916 / 54.68 | element 13 |
| 24 | 84.296 | 11.94 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.20042E-05 | 2.38213E-09 | -2.73467E-12 |
| 4 | 0 | -5.23359E-07 | 7.45881E-09 | 1.61344E-11 |
| 16 | 0 | -1.14003E-05 | 1.53037E-08 | 0 |
| 17 | 0 | -7.07063E-06 | 7.53398E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.59 | mm | 0.0984 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.815 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
