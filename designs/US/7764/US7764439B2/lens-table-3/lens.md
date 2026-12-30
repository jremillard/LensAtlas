# Zoom lens, 8 elements, 6.72 mm, f/3

- lens: US7764439B2/lens-table-3
- source: US7764439B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.72
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 6.72 mm at f/3.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -207.236 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 26.58 | 0.2 | air |  |
| 3 | 12.563 | 4 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -22.139 | 1.1 | air | asphere |
| 5 | -10.191 | 0.9 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 4.658 | 1.07 | air | asphere |
| 7 | 7.375 | 1.7 | 1.92286 / 18.9 | element 4 |
| 8 | 15.578 | 9.88 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.901 | 2.5 | 1.72916 / 54.68 | element 5 |
| 11 | -16.435 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 18.98 | 0.57 | air | asphere |
| 13 | 18.09 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 13.407 | 2.3 | air | asphere |
| 15 | 82.9 | 1.9 | 1.73077 / 40.51 | element 8, asphere |
| 16 | -29.635 | 6.35 | air | asphere |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.021 | -1.64953E-06 | -2.18106E-06 | 3.97851E-08 |
| 4 | -9.819 | 3.43636E-05 | -2.17278E-06 | 5.80156E-08 |
| 5 | -12.89 | -1.33301E-04 | -3.88146E-05 | 5.02008E-06 |
| 6 | -2.045 | 2.73519E-03 | -1.56414E-04 | 1.52452E-05 |
| 12 | -53.993 | 1.0205E-03 | -1.34485E-04 | 9.98105E-06 |
| 14 | 0 | 2.43305E-03 | 1.83327E-04 | 8.10775E-06 |
| 15 | -2810.3 | -2.09125E-04 | -4.66061E-05 | 2.11256E-06 |
| 16 | 7.021 | -6.20436E-04 | -2.26702E-06 | -1.11042E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.72 | mm | 0.0269 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8, 14, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
