# Miniature camera lens, 4 elements, 8.74 mm, f/2.69

- lens: US10306031B2/embodiment-10
- source: US10306031B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.74
- f_number: 2.69
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 8.74 mm at f/2.69, with a half field of 18.8 degrees.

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
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.671 / 19.3 |  |
| 2 | infinity | 1 | air |  |
| 3 | infinity | -0.554 | air | stop |
| 4 | 2.352 | 1.781 | 1.545 / 56 | element 1, asphere |
| 5 | -10.054 | 0.143 | air | asphere |
| 6 | -2.516 | 0.413 | 1.614 / 26 | element 2, asphere |
| 7 | -57.137 | 0.627 | air | asphere |
| 8 | -29.165 | 0.708 | 1.614 / 26 | element 3, asphere |
| 9 | -2.126 | 0.159 | air | asphere |
| 10 | -1.097 | 0.486 | 1.584 / 28.2 | element 4, asphere |
| 11 | -2.308 | 3.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.39316 | -1.1424E-04 | 1.3064E-03 | -2.3475E-03 | 9.9706E-04 | -2.5634E-04 | 0 | 0 |
| 5 | -3.2086 | 2.5652E-02 | -2.7173E-02 | -8.3734E-03 | 1.1764E-02 | -3.6468E-03 | 3.6854E-04 | 0 |
| 6 | -1.0296 | 1.9914E-01 | -1.6334E-01 | 1.0156E-01 | -4.6715E-02 | 1.4236E-02 | -1.8741E-03 | 0 |
| 7 | -15.562 | 1.6764E-01 | -9.8702E-02 | 3.015E-02 | 3.7768E-02 | -4.0687E-02 | 1.2412E-02 | 0 |
| 8 | -54.527 | -5.0563E-02 | -7.9576E-03 | -6.0433E-02 | 7.3603E-02 | -5.4545E-02 | 1.5557E-02 | 0 |
| 9 | 1.0532 | -3.388E-02 | 4.1948E-02 | -7.0618E-02 | 6.8255E-02 | -3.1224E-02 | 6.6829E-03 | 0 |
| 10 | -0.61421 | 1.1074E-01 | 3.4923E-02 | -1.0518E-01 | 1.1345E-01 | -6.1173E-02 | 1.8628E-02 | -2.5584E-03 |
| 11 | 0.13385 | 7.922E-02 | 4.9329E-03 | -4.0352E-02 | 3.3454E-02 | -1.4847E-02 | 3.5135E-03 | -3.4406E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.74 | mm | 0.035 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.2 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
