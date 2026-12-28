# Miniature camera lens, 3 elements, 3.99 mm, f/2.43

- lens: US10031317B2/embodiment-8
- source: US10031317B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.43
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.99 mm at
f/2.43, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.37 | air | stop |
| 2 | 1.046 | 0.549 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.416 | 0.083 | air | asphere |
| 4 | -9.989 | 0.623 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.64 | 1.159 | air | asphere |
| 6 | -2.348 | 0.505 | 1.639 / 23.5 | element 3, asphere |
| 7 | -3.593 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.98183 | 3.9497E-02 | 3.3371E-01 | -1.0291E+00 | 1.6446E+00 | -8.851E-01 | 0 |
| 3 | 41.673 | 9.6055E-02 | 5.1733E-02 | -1.4696E-01 | 7.7619E-01 | -9.5869E-01 | 0 |
| 4 | 31.824 | 1.6607E-01 | 1.2189E-01 | -3.876E-01 | 9.253E-01 | -1.1126E+00 | 0 |
| 5 | -89.88 | 2.6107E+00 | -2.1137E+01 | 1.473E+02 | -5.9323E+02 | 1.2666E+03 | -1.0836E+03 |
| 6 | 0.63861 | 5.7408E-02 | -1.3229E+00 | 4.1269E+00 | -7.1585E+00 | 6.9024E+00 | -2.6428E+00 |
| 7 | -5.7821 | 4.4694E-03 | -7.1468E-01 | 1.4575E+00 | -1.6358E+00 | 9.5921E-01 | -2.1527E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.6 | mm | 0.101 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
