# Wide-angle lens, 7 elements, 4.738 mm, f/1.9

- lens: US12529871B2/embodiment-2
- source: US12529871B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.738
- f_number: 1.9
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Optical imaging lens
and imaging device". It has 7 elements and 2 aspheric surfaces. The focal length is 4.738 mm at
f/1.9, with a half field of 56.4 degrees.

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
- Half field: 56.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.207 | 1 | 1.83 / 42.7 | element 1 |
| 2 | 5.349 | 6.42 | air |  |
| 3 | -8.637 | 4.66 | 1.81 / 40.9 | element 2 |
| 4 | -13.253 | 0.08 | air |  |
| 5 | 17.85 | 2.4 | 1.85 / 32.3 | element 3 |
| 6 | -433.327 | 0.143 | air |  |
| 7 | infinity | 3.195 | air | stop in the patent, stop |
| 8 | 12.848 | 3.129 | 1.62 / 63.4 | 7 in the patent, element 4 |
| 9 | -73.063 | 0.153 | air | 8 in the patent |
| 10 | 10.962 | 3.237 | 1.59 / 68.5 | 9 in the patent, element 5 |
| 11 | -15.788 | 0.849 | 1.92 / 18.9 | 10 in the patent, element 6 |
| 12 | 12.407 | 0.629 | air | 11 in the patent |
| 13 | 13.842 | 2.4 | 1.81 / 40.9 | 12 in the patent, element 7, asphere |
| 14 | -47.622 | 0.691 | air | 13 in the patent, asphere |
| 15 | infinity | 1 | 1.52 / 64.2 | 14 in the patent |
| 16 | infinity | 5.011 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -2.598 | -3.095E-04 | -8.092E-06 | 4.427E-07 | -2.853E-08 | 6.936E-10 |
| 14 | 49.999 | 1.381E-04 | -7.097E-06 | 4.145E-07 | -1.928E-08 | 4.682E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.738 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.4 deg | 4.503 | mm | 0.0901 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
