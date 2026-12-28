# Miniature camera lens, 7 elements, 4.69 mm, f/2

- lens: US10197773B2/embodiment-2
- source: US10197773B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.69 mm at f/2, with a half
field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.33842 | 0.661 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.7508 | 0.04 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | 7.4457 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.3916 | 0.445 | air | asphere |
| 6 | -21.7109 | 0.381 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5361.4162 | 0.147 | air | asphere |
| 8 | 5.575 | 0.529 | 1.544 / 55.9 | element 4, asphere |
| 9 | -16.1758 | 0.515 | air | asphere |
| 10 | -1.28434 | 0.3 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.83118 | 0.035 | air | asphere |
| 12 | 4.4755 | 1.15 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.76393 | 0.325 | air | asphere |
| 14 | -3.3933 | 0.42 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.81978 | 0.7 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.980773 | -2.18593E-03 | -1.5407E-02 | 3.05338E-02 | -3.36226E-02 | 1.79152E-02 | -4.00474E-03 |
| 2 | -19.2188 | -6.46057E-02 | 7.63918E-02 | -4.29638E-02 | -2.10201E-03 | 1.22516E-02 | -3.93519E-03 |
| 4 | 8.90606 | -1.10653E-01 | 1.1345E-01 | -6.8013E-02 | 8.54602E-03 | 1.21194E-02 | -4.15964E-03 |
| 5 | -1.79159 | -4.86404E-02 | 5.13025E-02 | -3.24642E-02 | 1.32076E-02 | -2.83179E-03 | 1.09867E-03 |
| 6 | 0 | -3.93493E-02 | -1.80331E-02 | 4.6785E-03 | -9.93176E-03 | 0 | 0 |
| 7 | 0 | -9.08185E-02 | 1.74613E-02 | -1.60883E-02 | 1.152E-03 | 0 | 0 |
| 8 | -50 | -4.85174E-02 | -1.3163E-02 | 5.98634E-03 | -1.00384E-03 | -1.22616E-03 | 5.23056E-04 |
| 9 | -19.9836 | -2.6606E-02 | -3.07938E-02 | 6.93109E-03 | 7.89597E-04 | -3.12044E-04 | 1.91696E-05 |
| 10 | -2.3511 | 1.14859E-01 | -1.72783E-01 | 9.4589E-02 | -4.12706E-02 | 1.37733E-02 | -1.93858E-03 |
| 11 | -5.56653 | 2.33258E-02 | -5.37931E-02 | 2.74189E-02 | -1.10956E-02 | 2.94183E-03 | -2.89735E-04 |
| 12 | 0.111152 | -6.66847E-02 | 2.67368E-02 | -7.42114E-03 | 5.58018E-04 | -1.77933E-05 | 5.57785E-06 |
| 13 | -5.90226 | -2.36853E-02 | -4.13868E-03 | 9.41497E-03 | -3.69867E-03 | 5.80183E-04 | -3.25579E-05 |
| 14 | -3.47383 | -5.03202E-02 | 7.31438E-03 | -1.79551E-04 | 3.41602E-06 | 1.46128E-06 | -3.73207E-07 |
| 15 | -9.89411 | -2.43023E-02 | 4.35401E-03 | -6.10939E-04 | 5.28792E-05 | -2.74531E-06 | 6.39095E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.26 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.74 | mm | 0.318 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.69 | mm | 0.0615 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.44 | mm | 0.0675 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
