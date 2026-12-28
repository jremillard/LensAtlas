# Camera lens, 7 elements, 11.007 mm, f/1.86

- lens: US8879163B2/embodiment-1
- source: US8879163B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.007
- f_number: 1.86
- half_field_deg: 32.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has
7 elements and 8 aspheric surfaces. The focal length is 11.007 mm at f/1.86, with a half field of
32.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.979 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.2917 | 0.5 | 1.851348 / 40.1045 | element 1, asphere |
| 2 | 16.0439 | 3.876 | air | asphere |
| 3 | 24.5281 | 2.07 | 2.0027 / 19.317 | element 2 |
| 4 | 52.7 | 25.677 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 12.1278 | 3.15 | 1.77376 / 47.167 | element 3, asphere |
| 7 | 114 | 0.138 | air | asphere |
| 8 | 16.3964 | 3.75 | 1.83481 / 42.7207 | element 4 |
| 9 | -23.5538 | 0.851 | 1.7552 / 27.5305 | element 5 |
| 10 | 7.0649 | 3.24 | air |  |
| 11 | 9.8285 | 3.45 | 1.592014 / 67.0227 | element 6, asphere |
| 12 | 13.0352 | 5.953 | air | asphere |
| 13 | 68.7924 | 3.05 | 1.592014 / 67.0227 | element 7, asphere |
| 14 | -23.3099 | 5.065 | air | asphere |
| 15 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 16 | infinity | 0.15 | air |  |
| 17 | infinity | 0.5 | 1.556708 / 58.5624 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.033233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.27013E-05 | 2.33648E-07 | -1.18572E-09 | 2.70274E-12 |
| 2 | 0 | -3.15446E-05 | 1.57628E-07 | -5.07497E-10 | 9.20126E-13 |
| 6 | 0 | -5.93351E-05 | 3.90662E-07 | -1.58802E-08 | 3.16018E-10 |
| 7 | 0 | -1.09305E-05 | 7.4806E-07 | -1.07073E-08 | 2.98355E-10 |
| 11 | 0 | 2.93742E-05 | 3.24622E-06 | -7.05936E-08 | 2.04068E-09 |
| 12 | 0 | 1.82865E-04 | 6.01753E-06 | -1.65902E-07 | 5.31568E-09 |
| 13 | 0 | 3.25663E-06 | 2.78857E-07 | -5.22524E-09 | 5.52448E-11 |
| 14 | 0 | 5.699E-05 | -5.04925E-07 | 1.73218E-09 | 3.14415E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.007 | mm | 0.044 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
