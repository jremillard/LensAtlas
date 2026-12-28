# Miniature camera lens, 3 elements, 2.49 mm, f/2.5

- lens: US9244254B2/example-3
- source: US9244254B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.5
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.49 mm at f/2.5, with a half field of 42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.885 | 0.372 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 1.5 | 0.305 | air | asphere |
| 3 | 6.584 | 0.311 | 1.5346 / 56.1 | element 2, asphere |
| 4 | 12.857 | 0.316 | air | asphere |
| 5 | 1.986 | 0.935 | 1.5312 / 56 | element 3, asphere |
| 6 | 1.727 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.102E-01 | 5.464E-01 | -1.97E+00 | -1.466E+01 | 6.107E+01 | 3.134E+02 | -1.11E+03 |
| 2 | 0 | 4.084E-02 | 2.054E+00 | -1.045E+00 | -1.485E+01 | 7.93E+00 | 2.416E+02 | -2.945E+02 |
| 3 | 0 | -8.414E-01 | 4.046E+00 | -1.674E+01 | 3.548E+01 | -2.514E+01 | -2.261E+00 | -1.263E+01 |
| 4 | 0 | -1.089E+00 | 3.083E+00 | -7.419E+00 | 9.538E+00 | -3.42E+00 | 1.075E+00 | -2.67E+00 |
| 5 | 0 | -7.161E-01 | 3.426E-01 | -1.711E-01 | -1.885E-01 | 3.494E-01 | 3.349E-02 | -1.004E-01 |
| 6 | 0 | -2.384E-01 | 3.079E-03 | 3.764E-02 | -1.15E-02 | -7.92E-03 | 5.229E-03 | -8.834E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.81 | mm | 0.198 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 99.49 | mm | 0.796 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
