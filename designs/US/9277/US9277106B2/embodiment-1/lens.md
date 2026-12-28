# Camera lens, 6 elements, 20.51 mm, f/2.92

- lens: US9277106B2/embodiment-1
- source: US9277106B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.51
- f_number: 2.92
- half_field_deg: 35.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup apparatus". It
has 6 elements and 4 aspheric surfaces. The focal length is 20.51 mm at f/2.92, with a half field of
35.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236518.2 | 0.65 | 1.488 / 70.44 | element 1 |
| 2 | 13.68 | 2.12 | air |  |
| 3 | 22.1 | 1.55 | 1.773 / 49.62 | element 2 |
| 4 | -46.02 | 1 | air |  |
| 5 | infinity | 3.02 | air | stop |
| 6 | -7.54 | 0.76 | 1.821 / 24.06 | element 3, asphere |
| 7 | -16.25 | 0.63 | air | asphere |
| 8 | -22.51 | 3.86 | 1.729 / 54.67 | element 4 |
| 9 | -10.59 | 0.2 | air |  |
| 10 | 42.68 | 3.4 | 1.821 / 42.71 | element 5, asphere |
| 11 | -18.96 | 1.67 | air | asphere |
| 12 | 345.16 | 0.85 | 1.805 / 25.46 | element 6 |
| 13 | 19.628 | 19.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.6936 | -1.6827E-04 | -4.7832E-07 | -4.2364E-07 | 5.6542E-09 |
| 7 | 0 | 2.3987E-04 | 2.2947E-07 | -1.9253E-07 | 2.7918E-09 |
| 10 | 0 | -9.9471E-05 | 4.3063E-07 | 6.9506E-09 | -2.2838E-11 |
| 11 | 0 | -1.5205E-05 | -1.611E-07 | 8.2102E-09 | 1.5459E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.51 | mm | 0.082 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
