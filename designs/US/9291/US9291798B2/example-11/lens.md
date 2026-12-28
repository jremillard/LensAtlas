# Wide-angle lens, 6 elements, 5.759 mm, f/2.61

- lens: US9291798B2/example-11
- source: US9291798B2
- example: Example 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.759
- f_number: 2.61
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 5.759 mm at f/2.61, with a half field of 45.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.645 | 0.565 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 18.893 | 0.032 | air | asphere |
| 3 | infinity | 0.514 | air | stop |
| 4 | 68.525 | 0.39 | 1.6355 / 23.91 | element 2, asphere |
| 5 | 6.299 | 0.13 | air | asphere |
| 6 | 9.539 | 0.921 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -10.065 | 0.762 | air | asphere |
| 8 | -2.63 | 1.024 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -1.586 | 0.03 | air | asphere |
| 10 | 7.455 | 0.7 | 1.6355 / 23.91 | element 5, asphere |
| 11 | 4.517 | 0.414 | air | asphere |
| 12 | 4.968 | 0.934 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.042 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.636 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.343E-05 | -2.066E-03 | 1.401E-03 | -1.297E-03 | 0 | 0 |
| 2 | 0 | -3.91E-03 | -3.476E-03 | -7.714E-04 | -8.181E-04 | 0 | 0 |
| 4 | 0 | -1.396E-02 | -6.107E-03 | 6.014E-04 | -1.181E-03 | 0 | 0 |
| 5 | 0 | -9.859E-03 | 1.527E-03 | -9.641E-04 | 6.941E-05 | 0 | 0 |
| 6 | 0 | -8.799E-03 | 2.118E-03 | 1.897E-04 | -9.219E-05 | 0 | 0 |
| 7 | 0 | -4.773E-03 | -1.361E-03 | -1.95E-04 | -4.487E-05 | 0 | 0 |
| 8 | 0 | 2.518E-03 | 2.815E-03 | 1.128E-04 | -1.134E-04 | 0 | 0 |
| 9 | -2.422 | -2.843E-02 | 5.152E-03 | -4.842E-04 | 7.897E-05 | -3.041E-06 | 3.546E-08 |
| 10 | 0 | -5.843E-03 | -2.899E-04 | -7.986E-06 | 1.285E-06 | 1.488E-07 | -3.481E-08 |
| 11 | 0 | -1.01E-02 | -1.417E-04 | 2.549E-05 | -1.525E-06 | 1.974E-08 | -3.768E-10 |
| 12 | 0 | -1.775E-02 | 5.175E-04 | 5.221E-06 | -3.995E-07 | 7.138E-09 | -2.883E-10 |
| 13 | -4.772 | -8.886E-03 | 4.875E-04 | -2.013E-05 | 4.873E-07 | -7.89E-09 | 9.866E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.759 | mm | 0.023 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.7 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
