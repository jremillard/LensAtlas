# Miniature camera lens, 6 elements, 4.11 mm, f/2.2

- lens: US8861095B2/example-6
- source: US8861095B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.2
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.11 mm at f/2.2, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.552 | 0.686 | 1.535 / 56.1 | element 1, asphere |
| 2 | -22.004 | 0.055 | air | stop, asphere |
| 3 | 10.096 | 0.26 | 1.6355 / 24 | element 2, asphere |
| 4 | 2.181 | 0.581 | air | asphere |
| 5 | -17.376 | 0.283 | 1.6355 / 24 | element 3, asphere |
| 6 | -16.412 | 0.062 | air | asphere |
| 7 | -9.699 | 0.348 | 1.535 / 56.1 | element 4, asphere |
| 8 | -13.337 | 0.041 | air | asphere |
| 9 | -8.558 | 0.38 | 1.535 / 56.1 | element 5, asphere |
| 10 | -5.778 | 0.084 | air | asphere |
| 11 | 1.785 | 0.818 | 1.535 / 56.1 | element 6, asphere |
| 12 | 1.591 | 0.2 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.767E-03 | 3.088E-03 | 1.608E-02 | -7.735E-02 | 9.643E-02 | -4.41E-02 | 0 |
| 2 | 0 | -3.573E-02 | 1.693E-01 | -2.785E-01 | 1.771E-01 | 1.62E-02 | -6.102E-02 | 0 |
| 3 | 0 | -8.316E-02 | 2.926E-01 | -5.513E-01 | 7.063E-01 | -5.504E-01 | 1.834E-01 | 0 |
| 4 | 0 | -4.204E-02 | 1.608E-01 | -2.128E-01 | 3.952E-01 | -5.064E-01 | 2.762E-01 | 0 |
| 5 | 0 | -6.828E-02 | -2.723E-01 | 4.939E-01 | -6.149E-01 | 5.947E-01 | -2.528E-01 | 0 |
| 6 | 0 | -7.912E-02 | -2.01E-01 | 2.598E-01 | -8.081E-02 | 0 | 0 | 0 |
| 7 | 0 | -2.946E-01 | 5.469E-01 | -3.988E-01 | 1.42E-01 | -2.145E-02 | 0 | 0 |
| 8 | 0 | -4.228E-01 | 7.864E-01 | -8.057E-01 | 5.235E-01 | -2.07E-01 | 4.483E-02 | -4.098E-03 |
| 9 | 0 | 3.027E-01 | -3.065E-01 | 1.083E-01 | -1.408E-02 | 2.161E-03 | -1.109E-03 | 1.731E-04 |
| 10 | 0 | 3.516E-01 | -2.983E-01 | 1.102E-01 | -1.422E-02 | -4.752E-03 | 1.986E-03 | -1.991E-04 |
| 11 | -0.7985 | -2.713E-01 | 1.64E-01 | -6.532E-02 | 1.103E-02 | 2.609E-04 | -2.644E-04 | 1.971E-05 |
| 12 | -5.816 | -8.929E-02 | 2.946E-02 | -5.106E-03 | -1.94E-03 | 1.156E-03 | -2.087E-04 | 1.317E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
