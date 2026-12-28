# Miniature camera lens, 4 elements, 3.86 mm, f/2.9

- lens: US8879173B2/example-1
- source: US8879173B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.86 mm at f/2.9, with a half field of 36 degrees.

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
| 1 | 21.864 | 0.35 | 1.6142 / 26 | element 1, asphere |
| 2 | 3.942 | 0.05 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 1.167 | 0.517 | 1.5247 / 56.2 | element 2, asphere |
| 5 | 67.224 | 1 | air | asphere |
| 6 | -0.586 | 0.35 | 1.6142 / 26 | element 3, asphere |
| 7 | -1.384 | 0.05 | air | asphere |
| 8 | 0.969 | 0.94 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.599 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1825 | -9.516E-02 | -2.527E-02 | 8.363E-02 | -3.496E-02 | 0 | 0 | 0 |
| 2 | -2.9 | -3.724E-01 | 4.51E-01 | -3.888E-01 | 2.004E-01 | 0 | 0 | 0 |
| 4 | -6.839 | 2.518E-01 | -3.07E-01 | 4.098E-01 | -1.907E-01 | 0 | 0 | 0 |
| 5 | -45.43 | 4.704E-02 | -4.397E-02 | -9.463E-02 | 1.185E-01 | 0 | 0 | 0 |
| 6 | -3.217 | -3.41E-01 | 5.147E-02 | 7.612E-02 | -1.547E-01 | 3.503E-02 | 1.026E-01 | -2.71E-01 |
| 7 | -0.2938 | 2.002E-05 | 4.525E-02 | 4.123E-02 | -1.059E-02 | 0 | 0 | 0 |
| 8 | -7.58 | -2.171E-02 | -2.674E-03 | 3.063E-03 | -4.321E-04 | -4.584E-05 | 7.107E-06 | 1.472E-07 |
| 9 | -7.795 | -3.459E-02 | 5.139E-03 | -2.142E-03 | 4.452E-04 | -1.347E-06 | -6.215E-06 | -1.097E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
