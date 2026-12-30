# Zoom lens, 7 elements, 6.7 to 32.16 mm, f/3.6 to 4.12

- lens: US8896931B2/embodiment-2
- source: US8896931B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 32.16
- f_number: 3.6 to 4.12
- half_field_deg: 31.241 to 6.562
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 13 aspheric surfaces. The focal length is 6.7 to 32.16 mm at f/3.6 to 4.12, with a half
field of 31.24 to 6.562 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 3.6 | 31.241 | 0.855 | 17.02 | 5.164 | 8.64 |
| 2 | 14.679 | 4 | 14.066 | 9.998 | 7.87 | 2.963 | 10.84 |
| 3 | 32.16 | 4.12 | 6.562 | 17.504 | 0.37 | 1.509 | 12.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.831 | 0.8 | 1.635 / 23.868 | element 1, asphere |
| 2 | 44.377 | 1.096 | air | asphere |
| 3 | 20.687 | 4.79 | 1.531 / 55.907 | element 2, asphere |
| 4 | -26.739 | d4 | air | asphere |
| 5 | -13.038 | 0.7 | 1.531 / 55.907 | element 3, asphere |
| 6 | 5.124 | 1.761 | air | asphere |
| 7 | 9.649 | 1.88 | 1.635 / 23.868 | element 4, asphere |
| 8 | 22.869 | d8 | air | asphere |
| 9 | 9.847 | 0.855 | 1.583 / 59.46 | element 5, asphere |
| 10 | 16.166 | 1 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 7.939 | 3.3 | 1.497 / 81.558 | element 6, asphere |
| 13 | -9.83 | 0.882 | air | asphere |
| 14 | 9.794 | 0.55 | 1.635 / 23.868 | element 7, asphere |
| 15 | 5.072 | d15 | air |  |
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
| f_1 | focal length | position 1 | 6.7 | mm | 0.0268 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.679 | mm | 0.0587 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 32.16 | mm | 0.129 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
