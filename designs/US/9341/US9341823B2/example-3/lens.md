# Miniature camera lens, 5 elements, 2.868 mm, f/2.41

- lens: US9341823B2/example-3
- source: US9341823B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.868
- f_number: 2.41
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.868 mm at f/2.41, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 0.992 | 0.44 | 1.544 / 55.57 | element 1, asphere |
| 3 | -99 | 0.04 | air | asphere |
| 4 | -5.348 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.129 | 0.302 | air | asphere |
| 6 | -8.3 | 0.251 | 1.535 / 55.66 | element 3, asphere |
| 7 | -14.673 | 0.251 | air | asphere |
| 8 | -2.888 | 0.316 | 1.639 / 23.25 | element 4, asphere |
| 9 | -3.545 | 0.048 | air | asphere |
| 10 | 1.17 | 0.501 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.901 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.374E-02 | 2.73E-01 | -1.783E+00 | 3.586E+00 | -4.291E+00 | -4.355E+00 | 0 |
| 3 | 0 | 5.2E-03 | -1.981E+00 | 1.222E+01 | -4.218E+01 | 6.013E+01 | -2.592E+01 | 0 |
| 4 | -278.6 | 1.103E-01 | -1.097E+00 | 1.106E+01 | -4.183E+01 | 6.352E+01 | -2.292E+01 | 0 |
| 5 | 52.87 | 2.695E-01 | 8.808E-01 | -3.739E+00 | 1.399E+01 | -3.13E+01 | 3.811E+01 | 0 |
| 6 | 0 | -2.11E-01 | 1.98E-02 | -1.044E+01 | 7.813E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 1.949E-01 | -2.366E+00 | 3.382E+00 | 5.673E+00 | -2.508E+01 | 3.183E+01 | -1.423E+01 |
| 8 | -7.637 | 1.413E+00 | -5.208E+00 | 1.058E+01 | -1.629E+01 | 1.683E+01 | -1.029E+01 | 2.704E+00 |
| 9 | 4.099 | 8.432E-01 | -2.067E+00 | 2.39E+00 | -1.756E+00 | 7.865E-01 | -1.801E-01 | 1.317E-02 |
| 10 | -4.803 | -6.617E-01 | 4.509E-01 | -1.868E-01 | 9.543E-02 | -4.513E-02 | 1.161E-02 | -1.159E-03 |
| 11 | -5.518 | -3.569E-01 | 2.811E-01 | -1.986E-01 | 1.103E-01 | -4.099E-02 | 8.267E-03 | -6.576E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.868 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
