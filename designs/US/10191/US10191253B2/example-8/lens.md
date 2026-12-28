# Camera lens, 12 elements, 14.43 mm, f/1.29

- lens: US10191253B2/example-8
- source: US10191253B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.29
- half_field_deg: 41.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.43 mm
at f/1.29, with a half field of 41.35 degrees.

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
- Half field: 41.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.177 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17 | 4 | air |  |
| 3 | 21.613 | 1.5 | 1.497 / 81.55 | element 2, asphere |
| 4 | 16.408 | 3.71 | air | asphere |
| 5 | 33.13 | 4.48 | 1.96883 / 28 | element 3 |
| 6 | -186.862 | 1.04 | 1.54957 / 51.13 | element 4 |
| 7 | 14.44 | 9.33 | air |  |
| 8 | -18.541 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 28.572 | 5.84 | 1.72861 / 54.71 | element 6 |
| 10 | -30.117 | 1.54 | air |  |
| 11 | 286.405 | 4.55 | 1.99807 / 29.24 | element 7 |
| 12 | -33.276 | 0.43 | air |  |
| 13 | 36.446 | 3.78 | 1.72662 / 54.82 | element 8 |
| 14 | -2481.168 | 1.4 | air |  |
| 15 | infinity | 4.1 | air | stop |
| 16 | 84.278 | 1.2 | 1.88202 / 37.22 | element 9, asphere |
| 17 | 24.173 | 8.69 | air | asphere |
| 18 | 42.431 | 4.89 | 1.72905 / 54.69 | element 10, asphere |
| 19 | -31.908 | 2.1 | air | asphere |
| 20 | -82.933 | 1.5 | 1.84665 / 23.78 | element 11 |
| 21 | 36.531 | 5.54 | 1.60104 / 64.35 | element 12 |
| 22 | -28.145 | 13.06 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.19654E-05 | -2.8163E-07 | 7.08313E-13 |
| 4 | 0 | 5.38337E-05 | -3.12605E-07 | -7.1751E-10 |
| 16 | 0 | -1.30471E-05 | 1.96636E-07 | -5.69299E-10 |
| 17 | 0 | -7.78499E-06 | 1.8651E-07 | -3.57991E-10 |
| 18 | 0 | -1.3405E-07 | 8.63654E-09 | -4.17685E-11 |
| 19 | 0 | 2.46242E-05 | -1.08174E-08 | -3.39479E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.355 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
