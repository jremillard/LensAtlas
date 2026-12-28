# Miniature camera lens, 6 elements, 4.72 mm, f/2.3

- lens: US9341822B2/example-1
- source: US9341822B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 2.3
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.72 mm at f/2.3, with a half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.54 | 0.322 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.678 | 0.112 | air | stop, asphere |
| 3 | 2.631 | 0.705 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.753 | 0.03 | air | asphere |
| 5 | 13.124 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.91 | 0.954 | air | asphere |
| 7 | -2.274 | 0.465 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.665 | 0.128 | air | asphere |
| 9 | 2.594 | 0.6 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.271 | 0.415 | air | asphere |
| 11 | -2.621 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -43.371 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.594E-02 | -4.958E-03 | -6.808E-02 | 4.724E-02 | 7.098E-05 | -1.463E-02 | 4.207E-03 |
| 2 | 0 | -8.107E-02 | -9.566E-02 | -2.004E-02 | 2.865E-02 | 5.229E-02 | -5.644E-02 | 1.381E-02 |
| 3 | 0 | 3.973E-02 | -5.155E-02 | 1.13E-03 | 6.108E-03 | 1.955E-02 | -1.407E-02 | -9.526E-04 |
| 4 | 0 | 3.136E-02 | -2.899E-03 | 2.852E-03 | -1.87E-02 | 4.596E-03 | -7.942E-05 | -5.084E-04 |
| 5 | 0 | -1.519E-01 | 2.58E-02 | -4.738E-04 | 1.868E-03 | 1.413E-02 | -9.547E-03 | 2.189E-03 |
| 6 | 0 | -1.511E-01 | 4.516E-02 | -1.755E-03 | 2.979E-04 | -4.743E-03 | 7.871E-03 | -2.368E-03 |
| 7 | 0 | 1.374E-01 | -9.27E-02 | 7.188E-02 | -7.831E-02 | 5.426E-02 | -2.37E-02 | 3.688E-03 |
| 8 | 0 | 7.577E-02 | 2.107E-02 | -4.554E-03 | 2.116E-03 | -5.293E-03 | 1.77E-03 | 2.075E-05 |
| 9 | 0 | -1.573E-01 | 3.006E-02 | 2.872E-03 | -7.123E-03 | 1.359E-03 | 2.254E-04 | -5.339E-05 |
| 10 | 0 | -1.77E-01 | 4.465E-02 | -1.142E-02 | 1.116E-03 | 2.618E-04 | -6.69E-05 | 3.254E-06 |
| 11 | 0 | -1.005E-02 | 1.677E-02 | -3.286E-03 | 5.634E-04 | -7.823E-05 | 2.687E-06 | 3.551E-07 |
| 12 | 0 | -3.064E-02 | 2.21E-02 | -5.737E-03 | 5.547E-04 | 1.202E-05 | -5.825E-06 | 2.882E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
