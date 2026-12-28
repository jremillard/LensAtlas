# Camera lens, 12 elements, 17.27 mm, f/1.29

- lens: US10191253B2/example-2
- source: US10191253B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.29
- half_field_deg: 36.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 17.27 mm
at f/1.29, with a half field of 36.47 degrees.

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
- Half field: 36.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 15.321 | 7.79 | air | asphere |
| 3 | 51.957 | 4.18 | 2.00069 / 25.46 | element 2 |
| 4 | -40.711 | 1.67 | 1.58144 / 40.75 | element 3 |
| 5 | 18.522 | 6.11 | air |  |
| 6 | -15.466 | 2.14 | 1.80518 / 25.42 | element 4 |
| 7 | 40.917 | 5.53 | 1.72916 / 54.68 | element 5 |
| 8 | -29.285 | 0.4 | air |  |
| 9 | 477.426 | 3.4 | 2.001 / 29.13 | element 6 |
| 10 | -41.268 | 0.4 | air |  |
| 11 | 76.38 | 3.61 | 1.72916 / 54.68 | element 7 |
| 12 | -64.022 | 0.6 | air |  |
| 13 | infinity | 0.6 | air | stop |
| 14 | 25.427 | 2.74 | 1.43875 / 94.93 | element 8 |
| 15 | 49.067 | 4.29 | air |  |
| 16 | 100.636 | 1.2 | 1.88202 / 37.22 | element 9, asphere |
| 17 | 20.772 | 7.85 | air | asphere |
| 18 | 52.118 | 6.63 | 1.43875 / 94.93 | element 10 |
| 19 | -25.082 | 0.4 | air |  |
| 20 | 35.5 | 5.63 | 1.43875 / 94.93 | element 11 |
| 21 | -35.582 | 4.29 | air |  |
| 22 | -25.262 | 1.5 | 1.84666 / 23.78 | element 12 |
| 23 | -38.219 | 11.33 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.25493E-06 | 3.64926E-09 | 2.64667E-11 |
| 2 | -0.044 | -3.93649E-06 | -2.5751E-08 | -7.47822E-11 |
| 16 | 0 | -3.64663E-05 | 7.1628E-08 | -1.39163E-10 |
| 17 | 0 | -2.996E-05 | 3.10159E-08 | -1.2213E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.47 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
