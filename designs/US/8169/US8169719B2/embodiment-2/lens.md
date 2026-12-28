# Miniature camera lens, 3 elements, 5.2 mm, f/2.8

- lens: US8169719B2/embodiment-2
- source: US8169719B2
- example: Numerical Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.8
- half_field_deg: 32.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image capture lens and image capture
apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 5.2 mm at f/2.8, with a
half field of 32.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.515 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.931 | 1.12 | 1.583 / 59.5 | element 1, asphere |
| 2 | 5.389 | 0.3 | air | asphere |
| 3 | infinity | 0.75 | air | stop |
| 4 | -1.375 | 0.75 | 1.821 / 24.1 | element 2, asphere |
| 5 | -1.88 | 0.22 | air | asphere |
| 6 | 4.17 | 1.57 | 1.53 / 55.8 | element 3, asphere |
| 7 | 6.37 | 1.23 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6858 | 1.391E-02 | 8.98E-05 | 2.696E-03 | -7.952E-04 | 0 | 0 | 0 |
| 2 | 18.4882 | -1.557E-02 | -1.068E-02 | 7.844E-04 | -4.827E-03 | 0 | 0 | 0 |
| 4 | -0.6311 | -3.887E-02 | -6.302E-03 | 5.866E-02 | -2.294E-01 | 2.953E-01 | -1.378E-01 | -3.743E-03 |
| 5 | 0.4237 | -2.418E-02 | 3.98E-02 | -1.249E-02 | 4.833E-03 | 0 | 0 | 0 |
| 6 | -48.0081 | -1.175E-02 | 4.749E-03 | -5.716E-04 | 2.676E-05 | 0 | 0 | 0 |
| 7 | -32.1804 | -1.473E-02 | 5.95E-05 | 9.708E-05 | -1.029E-06 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | -1.281E-05 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
