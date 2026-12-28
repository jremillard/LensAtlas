# Miniature camera lens, 6 elements, 4.29 mm, f/2.2

- lens: US9448387B2/example-3
- source: US9448387B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.29 mm at f/2.2, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.463 | 0.516 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -5.004 | 0.134 | air | stop, asphere |
| 3 | -9.355 | 0.72 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.972 | 0.039 | air | asphere |
| 5 | -5.603 | 0.279 | 1.6355 / 24 | element 3, asphere |
| 6 | 4.021 | 0.561 | air | asphere |
| 7 | -2.442 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -1.891 | 0.091 | air | asphere |
| 9 | 2.907 | 0.734 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.515 | 0.457 | air | asphere |
| 11 | -16.09 | 0.427 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.316 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.535E-02 | -1.917E-03 | -3.996E-02 | 2.333E-02 | 1.081E-02 | -2.193E-02 | 9.435E-03 |
| 2 | 0 | -2.325E-02 | 2.571E-03 | -2.87E-02 | 1.924E-02 | 2.771E-02 | -5.11E-02 | 2.623E-02 |
| 3 | 0 | 3.729E-02 | -2.472E-02 | 2.208E-02 | -5.372E-02 | 2.066E-02 | -5.735E-03 | 3.828E-03 |
| 4 | 0 | -1.774E-02 | -2.12E-02 | 2.435E-03 | 2.765E-04 | -1.088E-03 | 8.235E-04 | -8.619E-04 |
| 5 | 0 | -1.499E-01 | 4.691E-02 | 2.405E-02 | -6.608E-04 | 1.293E-02 | -1.463E-02 | 3.594E-03 |
| 6 | 0 | -9.285E-02 | 3.888E-02 | -1.381E-04 | 1.635E-03 | -6.993E-03 | 6.317E-03 | -2.025E-03 |
| 7 | 0 | 1.345E-01 | -1.21E-01 | 8.433E-02 | -5.928E-02 | 9.524E-03 | 5.904E-03 | -1.696E-03 |
| 8 | 0 | 3.338E-02 | 1.778E-02 | -1.402E-02 | 1.194E-03 | -1.082E-03 | 2.965E-04 | 2.943E-04 |
| 9 | 0 | -1.536E-01 | 5.27E-02 | -2.085E-02 | 2.263E-03 | -2.503E-04 | 1.772E-04 | -2.603E-05 |
| 10 | 0 | -1.236E-01 | 2.837E-02 | -8.354E-03 | 8.999E-04 | 2.096E-04 | -5.171E-05 | 2.609E-06 |
| 11 | 0 | -8.659E-02 | 1.54E-02 | 2.172E-04 | 2.345E-05 | -5.824E-05 | 6.479E-06 | -1.62E-07 |
| 12 | 0 | -9.707E-02 | 2.519E-02 | -3.641E-03 | 1.958E-04 | 8.746E-06 | -1.719E-06 | 6.825E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
