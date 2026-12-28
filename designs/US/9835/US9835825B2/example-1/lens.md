# Miniature camera lens, 6 elements, 4.84 mm, f/2.2

- lens: US9835825B2/example-1
- source: US9835825B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 2.2
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.84 mm at f/2.2, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.147 | 0.75 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 49.288 | 0.05 | air | asphere |
| 3 | -252.142 | 0.238 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.152 | 0.169 | air | asphere |
| 5 | 2.624 | 0.525 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 29.514 | 0.417 | air | asphere |
| 7 | -2.678 | 0.514 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.001 | 0.378 | air | asphere |
| 9 | 4.012 | 1.058 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.387 | 0.372 | air | asphere |
| 11 | 12.192 | 0.561 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.435 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.591 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.651E-03 | 2.384E-03 | -1.981E-02 | 6.32E-03 | 2.116E-03 | -3.372E-03 | 4.456E-04 |
| 2 | 0 | 1.57E-01 | -4.937E-01 | 5.793E-01 | -3.66E-01 | 1.02E-01 | 2.016E-03 | -5.193E-03 |
| 3 | 0 | 1.686E-01 | -4.813E-01 | 6.12E-01 | -3.522E-01 | 5.06E-02 | 3.578E-02 | -1.22E-02 |
| 4 | 0 | -5.766E-03 | -9.325E-02 | 1.702E-01 | -8.656E-02 | -8.893E-03 | 2.077E-02 | -4.651E-03 |
| 5 | 0 | -4.676E-02 | -5.403E-02 | 6.893E-02 | -7.953E-02 | 4.879E-02 | -1.631E-02 | 3.618E-03 |
| 6 | 0 | 5.094E-03 | -1.147E-02 | -3.057E-02 | 1.582E-02 | -1.131E-03 | -3.552E-04 | 5.587E-04 |
| 7 | 0 | -3.051E-02 | 4.035E-02 | -2.156E-02 | 1.693E-03 | 1.442E-03 | 2.68E-03 | -1.39E-03 |
| 8 | 0 | -1.234E-01 | 1.093E-01 | -6.345E-02 | 2.248E-02 | 1.499E-04 | -2.408E-03 | 3.863E-04 |
| 9 | 0 | -1.406E-01 | 6.219E-02 | -3.536E-02 | 1.057E-02 | 7.226E-04 | -1.522E-03 | 2.746E-04 |
| 10 | 0 | -6.282E-02 | 4.731E-03 | 1.11E-04 | -1.409E-04 | 1.992E-05 | 3.762E-07 | -1.462E-07 |
| 11 | 0 | -8.159E-02 | 1.341E-02 | -1.271E-04 | -1.035E-04 | 1.235E-06 | 8.329E-07 | -6.214E-08 |
| 12 | 0 | -8.376E-02 | 1.603E-02 | -1.408E-03 | 8.565E-06 | 4.676E-06 | -8.489E-09 | -1.595E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
