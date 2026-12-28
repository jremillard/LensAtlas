# Camera lens, 9 elements, 10.65 mm, f/1.47

- lens: US9435987B2/embodiment-5
- source: US9435987B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.65
- f_number: 1.47
- half_field_deg: 36.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens and electronic device
including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 10.65 mm at
f/1.47, with a half field of 36.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.108 | 1.1 | 1.805 / 40.9 | element 1, asphere |
| 2 | 11.92 | 6.16 | air | asphere |
| 3 | -21.3 | 0.8 | 1.593 / 68.62 | element 2 |
| 4 | -55.705 | 0.1 | air |  |
| 5 | 42.56 | 2.12 | 2.104 / 17.2 | element 3 |
| 6 | 243.369 | 18.07 | air |  |
| 7 | 25.486 | 2.75 | 1.69 / 53 | element 4, asphere |
| 8 | 62.982 | 0.1 | air | asphere |
| 9 | 19.691 | 3.35 | 1.911 / 35.25 | element 5 |
| 10 | 450.306 | 0.47 | air |  |
| 11 | 17.386 | 4.3 | 1.729 / 54.67 | element 6 |
| 12 | -163.653 | 0.82 | 1.923 / 20.88 | element 7 |
| 13 | 9.593 | 6.38 | air |  |
| 14 | infinity | 1.8 | air | stop in the patent, stop |
| 15 | 22.52 | 2.17 | 1.771 / 47.1 | element 8, asphere |
| 16 | 303.685 | 7 | air | asphere |
| 17 | 21.908 | 2.48 | 1.719 / 52.39 | element 9 |
| 18 | 84.428 | 5.29 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.517 / 64.2 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.983463E-05 | 6.153344E-08 | -1.69374E-10 | 2.441991E-13 |
| 2 | -1 | 1.190639E-05 | 1.269381E-09 | 4.512038E-11 | -2.187866E-13 |
| 7 | -0.219732 | -3.09605E-05 | -5.913782E-08 | -1.809691E-09 | 0 |
| 8 | 24.999521 | -2.153684E-05 | -1.034511E-07 | -1.989367E-09 | 0 |
| 15 | 0 | 7.964711E-05 | 5.682117E-07 | 1.603637E-08 | 0 |
| 16 | 0 | 9.895032E-05 | 5.754636E-07 | 2.168339E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.65 | mm | 0.0426 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
