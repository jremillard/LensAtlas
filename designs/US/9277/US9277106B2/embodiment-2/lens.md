# Camera lens, 5 elements, 20.6 mm, f/2.88

- lens: US9277106B2/embodiment-2
- source: US9277106B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 2.88
- half_field_deg: 35.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup apparatus". It
has 5 elements and 6 aspheric surfaces. The focal length is 20.6 mm at f/2.88, with a half field of
35.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1022.39 | 1.14 | 1.729 / 54.04 | element 1, asphere |
| 2 | -35.21 | 1.06 | air | asphere |
| 3 | infinity | 3.75 | air | stop |
| 4 | -6.33 | 1.1 | 1.689 / 31.16 | element 2, asphere |
| 5 | -21.32 | 0.35 | air | asphere |
| 6 | -22.09 | 4 | 1.729 / 54.67 | element 3 |
| 7 | -10.12 | 0.2 | air |  |
| 8 | 20.82 | 4.5 | 1.821 / 42.71 | element 4, asphere |
| 9 | -20.92 | 1.2 | air | asphere |
| 10 | -137.97 | 0.85 | 1.847 / 23.78 | element 5 |
| 11 | 21.11 | 18.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.4483E-04 | -1.2417E-05 | 1.7909E-07 | -2.3036E-08 |
| 2 | 0 | -2.1682E-04 | -1.0593E-05 | -2.0068E-07 | -9.3799E-09 |
| 4 | 0.2059 | -2.3613E-04 | 5.5588E-06 | -6.0342E-08 | -1.2556E-08 |
| 5 | 0 | -4.1063E-04 | 8.9373E-06 | -2.0856E-07 | 2.0976E-09 |
| 8 | 1.5894 | -9.6629E-05 | 1.7726E-07 | -1.8341E-09 | 1.0548E-11 |
| 9 | 0 | 6.9063E-05 | -2.7205E-07 | 7.8691E-10 | 1.224E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
