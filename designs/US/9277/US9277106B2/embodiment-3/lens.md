# Camera lens, 6 elements, 28.13 mm, f/2.87

- lens: US9277106B2/embodiment-3
- source: US9277106B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.13
- f_number: 2.87
- half_field_deg: 26.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup apparatus". It
has 6 elements and 5 aspheric surfaces. The focal length is 28.13 mm at f/2.87, with a half field of
26.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.79 | 0.75 | 1.617 / 31 | element 1 |
| 2 | 12.24 | 1.73 | 1.773 / 49.62 | element 2 |
| 3 | 35.7 | 1.82 | air |  |
| 4 | infinity | 6.2 | air | stop |
| 5 | -7.33 | 0.75 | 1.689 / 31.16 | element 3, asphere |
| 6 | -28.75 | 0.3 | air | asphere |
| 7 | -32.58 | 2.34 | 1.773 / 49.62 | element 4 |
| 8 | -12.69 | 0.2 | air |  |
| 9 | 14.79 | 4.05 | 1.773 / 49.46 | element 5, asphere |
| 10 | -23.15 | 1.2 | air | asphere |
| 11 | -36.07 | 0.85 | 1.821 / 42.7 | element 6 |
| 12 | 23.88 | 18.15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.0879 | -2.3698E-04 | 1.609E-05 | -5.8006E-07 | 8.7765E-09 |
| 6 | 0 | -4.8513E-04 | 1.8175E-05 | -3.9395E-07 | 4.133E-09 |
| 9 | 0.2115 | -1.6322E-04 | 5.7318E-07 | -1.3319E-08 | 4.8852E-11 |
| 10 | 0 | 3.8232E-04 | -7.9918E-06 | 7.931E-08 | -3.5939E-10 |
| 12 | 0 | -1.6801E-04 | 4.7996E-06 | -6.2591E-08 | 2.9945E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.13 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
