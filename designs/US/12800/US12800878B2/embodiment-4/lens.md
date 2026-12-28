# Wide-angle lens, 7 elements, 4.38 mm, f/2.8

- lens: US12800878B2/embodiment-4
- source: US12800878B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
having the same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.38 mm at f/2.8,
with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.47 | 1.17 | 1.703 / 52.4 | element 1 |
| 2 | 7.57 | 1.31 | air |  |
| 3 | 3.82 | 3.25 | 1.536 / 56 | element 2, asphere |
| 4 | 1.99 | 3.3 | air | asphere |
| 5 | -7.32 | 1.81 | 1.536 / 56 | element 3, asphere |
| 6 | -6.04 | 0.72 | air | asphere |
| 7 | 5.8 | 1.75 | 1.514 / 69.5 | element 4 |
| 8 | -10.77 | 1.33 | air |  |
| 9 | infinity | 1.61 | air | stop |
| 10 | 13.56 | 1.73 | 1.589 / 61.1 | element 5 |
| 11 | -3.65 | 1.01 | 1.878 / 25.7 | element 6 |
| 12 | -20.26 | 0.62 | air |  |
| 13 | 9.91 | 2.39 | 1.536 / 56 | element 7, asphere |
| 14 | -10.47 | 0.66 | air | asphere |
| 15 | infinity | 0.9 | 1.569 / 56.4 |  |
| 16 | infinity | 1.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.5553 | 2.035E-03 | -4.672E-04 | 7.196E-05 | -1.144E-05 | 8.964E-07 | -3.696E-08 | 7.803E-10 |
| 4 | -0.7682 | 5.504E-03 | -1.152E-03 | -1.293E-03 | 5.35E-04 | -1.181E-04 | 1.707E-05 | -1.562E-06 |
| 5 | 0 | -3.664E-03 | -4.244E-04 | 4.473E-04 | -8.862E-05 | 5.675E-06 | 5.5065E-07 | -1.298E-07 |
| 6 | 0 | -1.413E-03 | -4.265E-04 | 6.189E-04 | -2.342E-04 | 4.96E-05 | -6.471E-06 | 5.148E-07 |
| 13 | 0 | 1.133E-02 | -5.796E-03 | 1.694E-03 | -3.406E-04 | 4.642E-05 | -4.141E-06 | 2.245E-07 |
| 14 | 0 | 2.836E-02 | -7.958E-03 | 1.011E-03 | 1.905E-05 | -1.504E-05 | 2.5115E-06 | -1.928E-07 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -6.415E-12 | -8.093E-15 |
| 4 | 8.018E-08 | -1.731E-09 |
| 5 | 9.501E-09 | -2.564E-10 |
| 6 | -2.282E-08 | 4.308E-10 |
| 13 | -6.385E-09 | 6.59E-11 |
| 14 | 7.525E-09 | -1.203E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
