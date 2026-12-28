# Miniature camera lens, 7 elements, 3.33 mm, f/2.2

- lens: US10067313B2/example-5
- source: US10067313B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.33 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.998 | 0.312 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.029 | 0.079 | air | stop, asphere |
| 3 | 2.212 | 0.529 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.987 | 0.031 | air | asphere |
| 5 | 12.215 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.749 | 0.629 | air | asphere |
| 7 | -2.154 | 0.407 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.267 | 0.039 | air | asphere |
| 9 | 5.866 | 0.333 | 1.6355 / 24 | element 5, asphere |
| 10 | 5.255 | 0.06 | air | asphere |
| 11 | 3.137 | 0.298 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 2.173 | 0.193 | air | asphere |
| 13 | 11397.59 | 0.297 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.258 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.273E-01 | 1.508E-01 | -6.904E-01 | 9.804E-01 | -4.571E-01 | -1.739E-01 | 1.781E-01 |
| 2 | 0 | -2.502E-01 | 3.963E-01 | -3.044E+00 | 7.055E+00 | -4.876E+00 | -2.735E+00 | 4.031E+00 |
| 3 | 0 | -8.921E-02 | -1.497E-01 | -6.485E-01 | 1.685E+00 | -5.815E-01 | -4.625E-01 | 1.919E-01 |
| 4 | 0 | -2.203E-01 | -1.224E-02 | 3.919E-02 | 5.267E-01 | -7.603E-01 | 4.83E-02 | 3.557E-01 |
| 5 | 0 | -2.164E-01 | -5.134E-01 | 1.864E+00 | -2.257E+00 | 7.562E-01 | 7.189E-01 | -4.85E-01 |
| 6 | 0 | -2.237E-02 | -4.625E-01 | 1.272E+00 | -1.689E+00 | 9.042E-01 | 8.765E-02 | -1.767E-01 |
| 7 | 0 | 1.892E-01 | -8.488E-02 | 1.915E-01 | -6.353E-03 | -4.467E-01 | 4.821E-01 | -1.72E-01 |
| 8 | 0 | 1.858E-01 | 5.304E-02 | 1.167E-01 | -6.23E-02 | -1.436E-02 | -1.115E-03 | 5.918E-03 |
| 9 | 0 | -1.667E-01 | 1.096E-01 | -8.725E-02 | 1.457E-02 | -4.883E-03 | -7.03E-03 | 4.503E-03 |
| 10 | 0 | -1.637E-01 | 6.542E-02 | -2.581E-02 | -1.078E-02 | 2.408E-03 | 1.127E-03 | 4.3E-04 |
| 11 | 0 | -2.019E-01 | -3.117E-03 | 2.04E-02 | -7.931E-05 | 4.201E-04 | -7.934E-05 | -1.698E-04 |
| 12 | 0 | -1.885E-01 | 3.279E-02 | 1.241E-03 | -2.764E-03 | -2.67E-04 | 1.32E-04 | 2.895E-05 |
| 13 | 0 | -1.08E-01 | 9.773E-02 | -4.668E-02 | 1.088E-02 | -3.651E-03 | 1.346E-03 | -1.71E-04 |
| 14 | 0 | -2.023E-01 | 1.308E-01 | -6.847E-02 | 2.473E-02 | -5.88E-03 | 7.92E-04 | -4.567E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
