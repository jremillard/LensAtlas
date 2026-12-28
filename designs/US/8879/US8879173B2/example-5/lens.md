# Miniature camera lens, 4 elements, 3.93 mm, f/2.9

- lens: US8879173B2/example-5
- source: US8879173B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.93 mm at f/2.9, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.266 | 0.34 | 1.6142 / 26 | element 1, asphere |
| 2 | 1.692 | 0.1 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 1.265 | 0.45 | 1.5247 / 56.2 | element 2, asphere |
| 5 | -15.176 | 1.125 | air | asphere |
| 6 | -0.546 | 0.35 | 1.6142 / 26 | element 3, asphere |
| 7 | -1.014 | 0.02 | air | asphere |
| 8 | 1.057 | 0.86 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.393 | 0.28 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.936E-01 | 4.98E-03 | 6.27E-02 | -9.322E-02 | 1.485E-03 | 1.773E-01 | -1.65E-01 |
| 2 | -13.55 | -1.281E-01 | -2.378E-01 | 1.123E-01 | 3.53E-01 | 6.343E-02 | -8.706E-01 | 3.776E-01 |
| 4 | -3.15 | 3.911E-02 | -3.177E-02 | -9.195E-03 | 6.068E-02 | 6.148E-03 | 4.211E-02 | 1.102E-03 |
| 5 | -3177 | 6.514E-02 | 3.131E-02 | 1.066E-02 | -1.007E-01 | 8.31E-03 | -1.264E-02 | 2.171E-01 |
| 6 | -3.005 | -2.496E-01 | 1.038E-01 | 4.788E-02 | -1.152E-02 | 1.523E-03 | 1.346E-02 | -1.747E-02 |
| 7 | -3.065 | -8.891E-02 | 2.755E-02 | 2.755E-02 | 8.117E-03 | -2.539E-03 | -2.846E-03 | 2.33E-04 |
| 8 | -7.241 | -5.166E-03 | -1.886E-03 | 3.678E-04 | 8.219E-05 | -3.132E-06 | -4.627E-06 | 3.669E-07 |
| 9 | -10.99 | -1.009E-02 | -9.874E-04 | 5.96E-05 | 1.283E-05 | 2.616E-06 | 6.416E-07 | -2.415E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
