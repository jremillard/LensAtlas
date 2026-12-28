# Miniature camera lens, 5 elements, 4.114 mm, f/2.25

- lens: US8953256B2/embodiment-1
- source: US8953256B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.114
- f_number: 2.25
- half_field_deg: 35.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.114 mm at f/2.25, with a half field of 35.54
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.845 | 0.607 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -4.394 | 0.095 | air | stop, asphere |
| 3 | -2.109 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -320.133 | 0.101 | air | asphere |
| 5 | 1.388 | 0.28 | 1.6355 / 23.91 | element 3, asphere |
| 6 | 1.583 | 0.727 | air | asphere |
| 7 | -2.47 | 0.733 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.977 | 0.08 | air | asphere |
| 9 | -10.888 | 0.682 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.378 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.817 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9747 | -5.756E-02 | 2.002E-02 | -1.532E-01 | 1.682E-01 | -1.595E-01 | 4.881E-02 | 5.531E-03 |
| 2 | 0 | 2.349E-02 | -8.065E-02 | 5.641E-02 | -6.549E-02 | 2.926E-02 | 3.643E-02 | -3.078E-02 |
| 3 | 0 | 3.022E-01 | -3.503E-01 | 3.165E-01 | 7.612E-02 | -4.527E-01 | 4.778E-01 | -1.845E-01 |
| 4 | 0 | -8.604E-03 | 1.116E-02 | 1.753E-02 | -1.747E-02 | 7.247E-02 | -5.004E-02 | -6.621E-03 |
| 5 | 0 | -3.013E-01 | 1.126E-01 | -3.369E-01 | 4.998E-01 | -2.571E-01 | 2.863E-02 | -3.037E-03 |
| 6 | 0 | -1.308E-02 | -2.645E-01 | 2.232E-01 | 2.465E-02 | -9.559E-02 | 3.916E-02 | -5.041E-03 |
| 7 | 0 | 2.594E-02 | 3.287E-03 | -3.194E-02 | 1.374E-01 | -1.82E-01 | 1.071E-01 | -2.666E-02 |
| 8 | -0.6302 | 2.636E-01 | -1.899E-01 | 1.494E-01 | -3.427E-02 | 4.925E-04 | -2.252E-03 | 9.666E-04 |
| 9 | 0 | -5.715E-02 | 9.65E-03 | 1.923E-02 | -1.11E-02 | 2.512E-03 | -2.322E-04 | 2.125E-06 |
| 10 | -8.778 | -8.884E-02 | 4.785E-02 | -2.236E-02 | 7.197E-03 | -1.491E-03 | 1.763E-04 | -9.004E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.114 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.516 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.342 | mm | 0.0267 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.583 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.54 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.98124): printed omega 35.54 does not go with IH 2.87; the
  near-identical embodiments 2-5 print 34.34-34.48, so omega is likely a misprint.
