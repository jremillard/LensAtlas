# Miniature camera lens, 6 elements, 4.33 mm, f/2.2

- lens: US9448387B2/example-1
- source: US9448387B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.33 mm at f/2.2, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.952 | 0.545 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -5.004 | 0.135 | air | stop, asphere |
| 3 | -6.123 | 0.687 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.024 | 0.039 | air | asphere |
| 5 | -6.319 | 0.276 | 1.6355 / 24 | element 3, asphere |
| 6 | 4.221 | 0.574 | air | asphere |
| 7 | -2.502 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -1.965 | 0.089 | air | asphere |
| 9 | 2.907 | 0.651 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.542 | 0.468 | air | asphere |
| 11 | -14.797 | 0.385 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.222 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.137E-02 | -2.984E-03 | -4.195E-02 | 2.21E-02 | 1.049E-02 | -2.184E-02 | 9.763E-03 |
| 2 | 0 | -2.31E-02 | 2.771E-03 | -2.867E-02 | 1.898E-02 | 2.73E-02 | -5.132E-02 | 2.649E-02 |
| 3 | 0 | 4.012E-02 | -2.211E-02 | 2.33E-02 | -5.307E-02 | 2.119E-02 | -5.489E-03 | 3.489E-03 |
| 4 | 0 | -1.972E-02 | -2.138E-02 | 2.704E-03 | 4.225E-04 | -1.088E-03 | 7.878E-04 | -8.316E-04 |
| 5 | 0 | -1.503E-01 | 4.707E-02 | 2.472E-02 | -1.528E-04 | 1.313E-02 | -1.462E-02 | 3.514E-03 |
| 6 | 0 | -8.746E-02 | 4.078E-02 | 9.095E-04 | 2.146E-03 | -6.727E-03 | 6.47E-03 | -1.933E-03 |
| 7 | 0 | 1.303E-01 | -1.218E-01 | 8.443E-02 | -5.973E-02 | 9.218E-03 | 5.782E-03 | -1.73E-03 |
| 8 | 0 | 3.252E-02 | 1.663E-02 | -1.486E-02 | 1.026E-03 | -1.109E-03 | 2.84E-04 | 2.827E-04 |
| 9 | 0 | -1.577E-01 | 5.096E-02 | -1.989E-02 | 2.009E-03 | -4.004E-04 | 1.63E-04 | -4.771E-06 |
| 10 | 0 | -1.226E-01 | 2.829E-02 | -8.356E-03 | 9.028E-04 | 2.097E-04 | -5.171E-05 | 2.624E-06 |
| 11 | 0 | -8.75E-02 | 1.549E-02 | 2.275E-04 | 2.362E-05 | -5.834E-05 | 6.461E-06 | -1.641E-07 |
| 12 | 0 | -9.992E-02 | 2.511E-02 | -3.639E-03 | 1.96E-04 | 8.694E-06 | -1.728E-06 | 6.77E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
