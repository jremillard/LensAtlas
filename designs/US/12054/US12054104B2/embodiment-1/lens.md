# Wide-angle lens, 6 elements, 3.462 mm, f/1.8

- lens: US12054104B2/embodiment-1
- source: US12054104B2
- example: Embodiment 1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.462
- f_number: 1.8
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens,
camera module and vehicle camera". It has 6 elements and 2 aspheric surfaces. The focal length is
3.462 mm at f/1.8, with a half field of 67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.888 | 1.2 | 1.569 / 56 | element 1 |
| 2 | 3.611 | 2.61 | air |  |
| 3 | 1243.35 | 0.8 | 1.497 / 81.6 | element 2 |
| 4 | 4.165 | 0.64 | air |  |
| 5 | 7.122 | 3.16 | 2.001 / 25.4 | element 3 |
| 6 | -21.368 | 0.15 | air |  |
| 7 | infinity | 0.67 | air | stop |
| 8 | -7.175 | 0.65 | 1.847 / 23.8 | element 4 |
| 9 | 5.476 | 2.55 | 1.755 / 52.3 | element 5 |
| 10 | -5.666 | 0.1 | air |  |
| 11 | 6.776 | 3.37 | 1.497 / 81.6 | element 6, asphere |
| 12 | -8.612 | 0.3 | air | asphere |
| 13 | infinity | 0.4 | 1.517 / 64.21 |  |
| 14 | infinity | 4.285 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.21 |  |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | -0.332 | -5.556E-04 | 7.015E-05 | -3.241E-06 | 1.517E-07 | 1.054E-10 |
| 12 | -1.325 | 1.05E-03 | -6.86E-05 | 1.659E-05 | -1.224E-06 | 4.111E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.462 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
