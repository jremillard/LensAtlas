# Zoom lens, 5 elements, 4.326 mm, f/2.6

- lens: US8760769B2/example-1
- source: US8760769B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.326
- f_number: 2.6
- half_field_deg: 31.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 5 elements and 8 aspheric
surfaces. The focal length is 4.326 mm at f/2.6, with a half field of 31.97 degrees.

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
- Half field: 31.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.894 | 0.9 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 9.756 | 5 | air | asphere |
| 3 | infinity | 11 | 1.713 / 53.9 |  |
| 4 | infinity | 1 | air |  |
| 5 | 11.39 | 1.26 | 1.6142 / 26 | element 2, asphere |
| 6 | 150.296 | 0.585 | air | asphere |
| 7 | -7.726 | 0.612 | 1.618 / 63.4 | element 3 |
| 8 | 16.195 | 13.9 | air |  |
| 9 | infinity | 0.14 | air | stop |
| 10 | 3.534 | 2.21 | 1.497 / 81.6 | element 4, asphere |
| 11 | -13.825 | 0.07 | air | asphere |
| 12 | 7.89 | 0.72 | 1.6142 / 26 | element 5, asphere |
| 13 | 3.867 | 2.92 | air | asphere |
| 14 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 15 | infinity | 6.5844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3232422 | 2.378219E-04 | -9.47964E-07 | 1.503126E-08 | -1.653783E-10 | 0 | 0 | 0 |
| 2 | -0.05487345 | 5.057938E-05 | 1.609065E-06 | -1.757842E-08 | -1.203175E-10 | -2.064675E-12 | -1.617405E-14 | 0 |
| 5 | -1.85 | -1.260197E-03 | -5.691917E-05 | -4.67993E-06 | 1.61075E-07 | 2.28449E-08 | -2.748551E-10 | 0 |
| 6 | 0.5 | -1.864404E-03 | -1.171388E-04 | 9.509283E-07 | 4.363748E-07 | 0 | 0 | 0 |
| 10 | -0.7513911 | 1.037444E-03 | -1.231682E-05 | 0 | 0 | 0 | 0 | 0 |
| 11 | -0.2611095 | 0 | -4.218384E-06 | -6.239724E-07 | -4.182303E-08 | 0 | 0 | 0 |
| 12 | -1.4 | 5.532891E-05 | -1.923531E-05 | -4.376703E-06 | -1.011446E-06 | 0 | 0 | 0 |
| 13 | 0.9478743 | 1.695413E-03 | 2.328653E-04 | -9.189209E-06 | -2.252695E-06 | -5.441142E-08 | -2.072506E-08 | 4.98829E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.326 | mm | 0.0173 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.702 | mm | 0.0388 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
