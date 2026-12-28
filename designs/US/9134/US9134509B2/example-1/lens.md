# Miniature camera lens, 4 elements, 3.73 mm, f/2.4

- lens: US9134509B2/example-1
- source: US9134509B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.4
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.73 mm at f/2.4, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.686 | 0.301 | 1.5351 / 56.1 | element 1, asphere |
| 2 | -2.329 | 0.179 | air | asphere |
| 3 | 1.511 | 0.717 | 1.5351 / 56.1 | element 2, stop, asphere |
| 4 | 24.149 | 0.742 | air | asphere |
| 5 | -0.589 | 0.283 | 1.6142 / 26 | element 3, asphere |
| 6 | -0.875 | 0.05 | air | asphere |
| 7 | 2.881 | 0.848 | 1.5351 / 56.1 | element 4, asphere |
| 8 | -16.035 | 0.2 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 10 | infinity | 2.064 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.824 | -1.247E-02 | 1.49E-03 | 2.796E-03 | -4.135E-04 | 0 | 0 | 0 |
| 2 | 0 | 5.469E-02 | -1.445E-02 | 7.287E-03 | -3.925E-04 | 0 | 0 | 0 |
| 3 | -3.275 | 4.305E-02 | 6.732E-03 | -4.926E-03 | -3.314E-02 | 0 | 0 | 0 |
| 4 | 0 | -6.739E-02 | -7.396E-02 | 7.107E-02 | -6.476E-02 | 0 | 0 | 0 |
| 5 | -2.377 | -5.025E-01 | 6.576E-01 | 6.524E-01 | -1.587E+00 | 4.704E-01 | 6.153E-01 | -3.462E-01 |
| 6 | -0.7686 | 6.618E-02 | 2.93E-01 | 1.672E-01 | -3.392E-01 | 1.112E-01 | 3.17E-02 | -1.767E-02 |
| 7 | -75.04 | 1.343E-02 | 6.944E-03 | -6.147E-03 | 1.824E-03 | 7.246E-05 | -1.192E-04 | 1.466E-05 |
| 8 | 0 | -3.417E-02 | 2.525E-02 | -8.31E-03 | 7.811E-04 | 2.376E-04 | -4.056E-05 | -4.818E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
