# Miniature camera lens, 4 elements, 4.112 mm, f/3.2

- lens: US7764442B2/example-2
- source: US7764442B2
- example: Practical Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.112
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Komatsulite Mfg. Co., Ltd. from the patent "Image taking lens". It has 4
elements and 8 aspheric surfaces. The focal length is 4.112 mm at f/3.2.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 1.981 | 0.693 | 1.5331 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -7.337 | 0.035 | air | 2 in the patent, asphere |
| 4 | 9.16 | 0.295 | 1.6142 / 25.4 | 3 in the patent, element 2, asphere |
| 5 | 2.146 | 1.002 | air | 4 in the patent, asphere |
| 6 | -4.566 | 0.724 | 1.5331 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.093 | 0.045 | air | 6 in the patent, asphere |
| 8 | 2.583 | 0.471 | 1.5331 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.89 | 0.6 | air | 8 in the patent, asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.795086 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.5678 | -1.066E-03 | -1.993E-02 | 1.232E-02 | -9.613E-03 | 0 |
| 3 | 38.28 | -7.022E-03 | -1.661E-02 | 2.209E-02 | -1.118E-03 | 0 |
| 4 | 14.24 | -5.208E-02 | -1.465E-04 | 7.146E-02 | -3.689E-02 | 0 |
| 5 | 1.474 | -5.223E-02 | -2.714E-03 | 4.349E-02 | -2.494E-02 | 0 |
| 6 | 4.25 | 6.035E-02 | -4.287E-02 | 2.293E-02 | -5.782E-03 | 8.216E-04 |
| 7 | -5.335 | -2.916E-02 | 1.959E-02 | -7.748E-03 | 4.514E-03 | -6.96E-04 |
| 8 | -7.513 | -6.796E-02 | 1.552E-02 | -2.881E-04 | -1.777E-04 | 4.634E-06 |
| 9 | -4.727 | -5.05E-02 | 1.312E-02 | -2.441E-03 | 2.923E-04 | -1.856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.112 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
