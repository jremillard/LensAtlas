# Miniature camera lens, 7 elements, 3.37 mm, f/2.2

- lens: US10067313B2/example-6
- source: US10067313B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.37 mm at f/2.2, with a half field of 37 degrees.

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
| 1 | 1.754 | 0.343 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 1.779 | 0.096 | air | stop, asphere |
| 3 | 2.057 | 0.5 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -5.203 | 0.03 | air | asphere |
| 5 | 8.41 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.2 | 0.403 | air | asphere |
| 7 | -1.58 | 0.346 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.643 | 0.047 | air | asphere |
| 9 | -10.498 | 0.47 | 1.5346 / 56.1 | element 5, asphere |
| 10 | -1.513 | 0.06 | air | asphere |
| 11 | 5.245 | 0.342 | 1.6355 / 24 | element 6, asphere |
| 12 | 4.341 | 0.168 | air | asphere |
| 13 | -3.342 | 0.365 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.33 | 0.25 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.251E-01 | 1.669E-01 | -6.668E-01 | 9.053E-01 | -5.258E-01 | -1.012E-01 | 1.986E-01 |
| 2 | 0 | -3.204E-01 | 4.458E-01 | -3.063E+00 | 6.788E+00 | -5.061E+00 | -1.504E+00 | 2.998E+00 |
| 3 | 0 | -1.54E-01 | -1.263E-01 | -7.686E-01 | 1.771E+00 | -6.823E-01 | -1.56E-01 | -3.715E-02 |
| 4 | 0 | -2.584E-01 | -2.428E-02 | 1.69E-01 | 3.337E-01 | -7.684E-01 | 3.283E-01 | 1.218E-01 |
| 5 | 0 | -2.665E-01 | -4.28E-01 | 1.683E+00 | -2.114E+00 | 5.449E-01 | 1.011E+00 | -5.988E-01 |
| 6 | 0 | -2.117E-02 | -4.541E-01 | 1.283E+00 | -1.782E+00 | 9.159E-01 | 1.749E-01 | -2.109E-01 |
| 7 | 0 | 1.878E-01 | -2.029E-01 | 3.026E-01 | 4.645E-02 | -5.625E-01 | 3.66E-01 | -2.208E-02 |
| 8 | 0 | 1.055E-01 | -1.02E-01 | 9.764E-02 | -3.036E-02 | 1.045E-05 | 6.11E-04 | 7.31E-03 |
| 9 | 0 | -1.538E-02 | 9.087E-02 | -1.159E-01 | 4.385E-02 | 4.559E-03 | -6.675E-03 | 2.121E-04 |
| 10 | 0 | 1.028E-01 | 5.866E-02 | 1.504E-02 | -1.355E-02 | -1.586E-03 | 3.238E-04 | 1.121E-04 |
| 11 | 0 | -1.681E-01 | 1.559E-02 | -2.368E-03 | 1.331E-02 | -5.693E-04 | -1.351E-03 | -1.707E-04 |
| 12 | 0 | -2.149E-01 | 5.93E-02 | 1.207E-03 | -3.015E-03 | 2.723E-04 | 1.587E-04 | -3.731E-05 |
| 13 | 0 | -6.768E-02 | 9.771E-02 | -3.986E-02 | 1.101E-02 | -3.971E-03 | 1.268E-03 | -1.682E-04 |
| 14 | 0 | -1.604E-01 | 1.128E-01 | -6.563E-02 | 2.48E-02 | -5.899E-03 | 7.955E-04 | -4.663E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
