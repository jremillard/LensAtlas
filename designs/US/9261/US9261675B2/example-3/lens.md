# Miniature camera lens, 5 elements, 3.785 mm, f/2.27

- lens: US9261675B2/example-3
- source: US9261675B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.785
- f_number: 2.27
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.785 mm at f/2.27, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.546 | 0.5 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.815 | 0.069 | air | asphere |
| 4 | -5.036 | 0.238 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.498 | 0.322 | air | asphere |
| 6 | 3.82 | 0.25 | 1.639 / 23.25 | element 3, asphere |
| 7 | 4.272 | 0.459 | air | asphere |
| 8 | -1.65 | 0.494 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.833 | 0.377 | air | asphere |
| 10 | -11.572 | 0.388 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.463 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.832 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1097 | -3.978E-02 | 5.5E-02 | -3.079E-01 | 4.082E-01 | -3.53E-01 | 5.217E-02 |
| 3 | 0 | -1.14E-01 | 5.69E-01 | -1.882E+00 | 3.563E+00 | -3.839E+00 | 1.659E+00 |
| 4 | 0 | -6.813E-02 | 9.081E-01 | -2.7E+00 | 5.028E+00 | -5.225E+00 | 2.233E+00 |
| 5 | 6.865 | -1.058E-01 | 5.3E-01 | -1.431E+00 | 2.432E+00 | -2.548E+00 | 1.019E+00 |
| 6 | 0 | -3.783E-01 | 1.508E-01 | -8.083E-01 | 1.409E+00 | -1.258E+00 | 4.887E-01 |
| 7 | 0 | -2.394E-01 | 3.933E-02 | -1.532E-01 | 1.601E-01 | 1.417E-02 | 1.849E-02 |
| 8 | 0 | -4.85E-03 | 1.953E-01 | -1.043E-01 | -1.341E-01 | 2.079E-01 | -7.832E-02 |
| 9 | -2.361 | -9.381E-02 | 8.733E-02 | 7.019E-03 | 1.961E-02 | -2.631E-02 | 5.495E-03 |
| 10 | 0 | -2.326E-02 | -1.761E-02 | 1.005E-02 | -2.561E-03 | 4.04E-04 | -2.949E-05 |
| 11 | -9.961 | -7.818E-02 | 2.868E-02 | -1.038E-02 | 2.205E-03 | -2.542E-04 | 1.007E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.785 | mm | 0.0151 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
