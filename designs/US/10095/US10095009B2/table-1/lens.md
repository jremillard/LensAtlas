# Camera lens, 14 elements, 56.68 mm, f/3.56

- lens: US10095009B2/table-1
- source: US10095009B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 3.56
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 2 aspheric surfaces. The focal length is 56.68 mm at f/3.56, with a half field of 13.9
degrees.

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
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.4577 | 4.3 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 103.1337 | 1.71 | 1.58144 / 40.75 | element 2 |
| 4 | 37.952 | 7.15 | 1.497 / 81.54 | element 3 |
| 5 | 1295.9911 | 14.332 | air |  |
| 6 | -114.4807 | 0.84 | 1.883 / 40.76 | element 4 |
| 7 | 54.623 | 1.998 | air |  |
| 8 | -39.704 | 0.85 | 1.72916 / 54.68 | element 5 |
| 9 | 39.704 | 2.2 | 1.92286 / 20.88 | element 6 |
| 10 | 503.7335 | 15.857 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 35.2473 | 3.2 | 1.72777 / 40.33 | element 7, asphere |
| 13 | 302.5188 | 6.51 | air | asphere |
| 14 | 68.0514 | 5.7 | 1.43875 / 94.93 | element 8 |
| 15 | -23.0494 | 0.3 | air |  |
| 16 | 40.9271 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 20.289 | 6.488 | air |  |
| 18 | 28.8457 | 3.86 | 1.7432 / 49.34 | element 10 |
| 19 | -43.307 | 0.85 | 1.801 / 34.97 | element 11 |
| 20 | 107.9227 | 15.478 | air |  |
| 21 | infinity | 2.61 | 1.92286 / 18.9 | element 12 |
| 22 | -68.185 | 1.1 | 1.72916 / 54.68 | element 13 |
| 23 | 27.9438 | 6.213 | air |  |
| 24 | infinity | 3.58 | 1.48749 / 70.23 | element 14 |
| 25 | -55.5622 | 19.027 | air |  |
| 26 | infinity | 0.6 | 1.54763 / 54.98 |  |
| 27 | infinity | 0.81 | air |  |
| 28 | infinity | 1.55 | 1.54763 / 54.98 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 31 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.214998E-05 | 4.7067069E-06 | -3.4603603E-06 | 4.1742359E-07 | -1.8773629E-08 | -1.2486166E-09 | 9.5621054E-11 |
| 13 | 0 | 8.2860572E-07 | 1.5620405E-05 | 4.0098895E-07 | -3.0524648E-07 | 4.2803201E-08 | -4.0112483E-10 | -3.4720627E-10 |

| surface | A10 |
|---|---|
| 12 | -5.6719225E-12 |
| 13 | 1.4077889E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
