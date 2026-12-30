# Zoom lens, 7 elements, 6.7 mm, f/3.6

- lens: US8896931B2/embodiment-2
- source: US8896931B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 3.6
- half_field_deg: 31.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 13 aspheric surfaces. The focal length is 6.7 mm at f/3.6, with a half field of 31.24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.241 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.831 | 0.8 | 1.635 / 23.868 | element 1, asphere |
| 2 | 44.377 | 1.096 | air | asphere |
| 3 | 20.687 | 4.79 | 1.531 / 55.907 | element 2, asphere |
| 4 | -26.739 | 0.855 | air | asphere |
| 5 | -13.038 | 0.7 | 1.531 / 55.907 | element 3, asphere |
| 6 | 5.124 | 1.761 | air | asphere |
| 7 | 9.649 | 1.88 | 1.635 / 23.868 | element 4, asphere |
| 8 | 22.869 | 17.02 | air | asphere |
| 9 | 9.847 | 0.855 | 1.583 / 59.46 | element 5, asphere |
| 10 | 16.166 | 1 | air | asphere |
| 11 | infinity | 5.163 | air | stop |
| 12 | 7.939 | 3.3 | 1.497 / 81.558 | element 6, asphere |
| 13 | -9.83 | 0.882 | air | asphere |
| 14 | 9.794 | 0.55 | 1.635 / 23.868 | element 7, asphere |
| 15 | 5.072 | 8.64 | air |  |
| 16 | infinity | 0.38 | 1.552 / 63.423 |  |
| 17 | infinity | 1.84 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.197 |  |
| 19 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.23E-06 | 1.429E-07 | -1.169E-09 | 0 |
| 2 | 0 | 3.414E-05 | -4.21E-07 | 1.949E-09 | 0 |
| 3 | 0 | 4.608E-05 | -8.4E-07 | 2.213E-09 | 0 |
| 4 | 0 | 5.968E-05 | -4.702E-07 | 5.611E-10 | 0 |
| 5 | 0 | 4.208E-04 | -1.374E-06 | 0 | 0 |
| 6 | 0 | -8.908E-04 | 6.322E-05 | -3.601E-06 | 4.788E-08 |
| 7 | 0 | -3.301E-04 | 5.052E-05 | -2.322E-06 | 0 |
| 8 | 0 | -2.327E-04 | 2.622E-05 | -2.085E-06 | 0 |
| 9 | 0 | -2.108E-04 | -2.647E-06 | 9.534E-07 | -1.048E-07 |
| 10 | 0 | -1.432E-04 | 6.335E-06 | 0 | 0 |
| 12 | 0 | -1.046E-03 | -3.709E-05 | -2.441E-06 | 1.3E-07 |
| 13 | 0 | -1.207E-03 | 4.481E-06 | 0 | 0 |
| 14 | 0 | -9.361E-04 | 1.545E-05 | 2.319E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
