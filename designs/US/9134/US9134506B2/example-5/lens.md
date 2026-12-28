# Miniature camera lens, 5 elements, 3.19 mm, f/2.5

- lens: US9134506B2/example-5
- source: US9134506B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.5
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.19 mm at f/2.5, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.268 | 0.449 | 1.544 / 55.6 | element 1, asphere |
| 3 | -6.854 | 0.057 | air | asphere |
| 4 | -2.63 | 0.249 | 1.638 / 23.3 | element 2, asphere |
| 5 | -116.817 | 0.179 | air | asphere |
| 6 | 6.204 | 0.35 | 1.535 / 56.1 | element 3, asphere |
| 7 | 4.962 | 0.267 | air | asphere |
| 8 | -2.044 | 0.394 | 1.544 / 55.6 | element 4, asphere |
| 9 | -0.864 | 0.422 | air | asphere |
| 10 | -3.708 | 0.253 | 1.525 / 56 | element 5, asphere |
| 11 | 1.228 | 0.2 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.152 | 3.501E-03 | -1.634E-01 | -2.811E-01 | -3.914E-01 | 0 | 0 | 0 |
| 3 | 0 | -1.286E-01 | -5.334E-02 | 1.076E-01 | -1.282E+00 | 1.649E+00 | 0 | 0 |
| 4 | 0 | 3.21E-01 | 3.858E-01 | -3.596E-01 | -1.138E+00 | 3.001E+00 | 0 | 0 |
| 5 | 0 | 3.452E-01 | 3.284E-01 | -4.639E-01 | 2.984E-01 | 1.845E+00 | -2.935E+00 | 0 |
| 6 | 0 | -3.907E-01 | 1.093E-01 | 1.397E-02 | -2.988E-01 | 9.038E-01 | 1.39E+00 | -5.985E+00 |
| 7 | -0.7049 | -1.959E-01 | -1.69E-01 | 4.515E-02 | -8.626E-02 | 8.308E-02 | 9.941E-02 | -6.472E-02 |
| 8 | -15.43 | 1.193E-01 | -1.676E-01 | -1.222E-01 | 9.159E-03 | -4.53E-02 | 2.323E-02 | 0 |
| 9 | -3.578 | 8.147E-03 | 1.584E-01 | -1.794E-01 | 8.399E-02 | -1.299E-02 | -1.241E-03 | 0 |
| 10 | 0 | -2.145E-01 | 7.398E-02 | 4.527E-04 | 1.37E-04 | -3.469E-04 | -9.85E-05 | 0 |
| 11 | -12.67 | -1.835E-01 | 9.032E-02 | -2.976E-02 | 4.709E-03 | -3.381E-04 | 3.175E-05 | -1.132E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.9 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
