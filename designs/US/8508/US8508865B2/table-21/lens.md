# Miniature camera lens, 4 elements, 3.329 mm, f/2.5

- lens: US8508865B2/table-21
- source: US8508865B2
- example: Table 21, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.329
- f_number: 2.5
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.329 mm at f/2.5, with a half field of 34
degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.592 | 0.564 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -5.762 | 0.053 | air | 2 in the patent, asphere |
| 4 | 42.135 | 0.316 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.374 | 0.767 | air | 4 in the patent, asphere |
| 6 | -2.179 | 0.492 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.907 | 0.11 | air | 6 in the patent, asphere |
| 8 | 2.701 | 0.441 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.889 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.53 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.63815 | 9.4466E-03 | -7.3373E-03 | -4.9611E-02 | -2.8483E-02 | 0 |
| 3 | -179.01 | -1.2458E-02 | -9.2264E-02 | 7.2402E-02 | -1.4473E-01 | 0 |
| 4 | 0 | 9.1625E-02 | -2.7859E-01 | 4.4349E-01 | -2.8324E-01 | 0 |
| 5 | 3.6841 | 1.0454E-02 | -1.5106E-01 | 2.9154E-01 | -1.6937E-01 | 0 |
| 6 | -0.67099 | 1.8272E-02 | -1.2868E-01 | 1.1018E-01 | -7.8183E-02 | 2.2703E-02 |
| 7 | -4.1203 | -1.238E-01 | 3.3845E-02 | -1.7766E-03 | 2.1553E-02 | -3.7712E-03 |
| 8 | 0.42483 | -2.0982E-01 | 6.7191E-02 | 5.8575E-03 | -8.1374E-03 | 1.2226E-03 |
| 9 | -5.7083 | -1.2605E-01 | 5.1304E-02 | -1.6844E-02 | 3.4223E-03 | -3.4031E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.329 | mm | 0.0133 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
