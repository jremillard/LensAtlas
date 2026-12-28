# Miniature camera lens, 4 elements, 4.694 mm, f/2.81

- lens: US8477435B2/example-5
- source: US8477435B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.694
- f_number: 2.81
- half_field_deg: 31.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.694 mm at f/2.81, with a half field of 31.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.463 | 0.6624 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 9.018 | 0.1 | air | asphere |
| 4 | 3.158 | 0.384 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.605 | 0.554 | air | asphere |
| 6 | -3.029 | 0.3998 | 1.6142 / 26 | element 3, asphere |
| 7 | -2.987 | 0.05 | air | asphere |
| 8 | 20.341 | 1.4069 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -100.001 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.3279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.306906 | -1.485998E-02 | 1.151919E-02 | -2.442641E-02 | 0 | 0 | 0 | 0 |
| 3 | -716.0359 | -6.033441E-02 | 2.895241E-02 | -8.510955E-03 | 0 | 0 | 0 | 0 |
| 4 | -60.28629 | -6.61494E-02 | -3.122196E-02 | 6.24392E-02 | 0 | 0 | 0 | 0 |
| 5 | 0.0252558 | -1.556932E-01 | 3.067661E-01 | -7.669839E-01 | 1.967142E+00 | -3.33253E+00 | 3.177894E+00 | -1.19158E+00 |
| 6 | 0 | -3.124156E-02 | 8.980145E-02 | -6.401821E-02 | 4.144297E-01 | -1.852801E+00 | 2.585897E+00 | -1.238748E+00 |
| 7 | -7.531006 | -1.101156E-01 | 2.355281E-01 | -1.876796E-01 | 9.394495E-02 | -1.6381E-02 | -1.206296E-02 | 4.63025E-03 |
| 8 | 0 | -9.467843E-02 | 6.561382E-02 | -1.054401E-02 | -4.397847E-03 | 2.067682E-03 | -3.350817E-04 | 2.265124E-05 |
| 9 | 0 | -1.426804E-02 | -1.929451E-02 | 7.233309E-03 | -3.950894E-05 | -7.622066E-04 | 1.968331E-04 | -1.538948E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.694 | mm | 0.0188 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
