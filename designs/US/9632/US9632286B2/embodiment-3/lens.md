# Miniature camera lens, 4 elements, 2.325 mm, f/1.8

- lens: US9632286B2/embodiment-3
- source: US9632286B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.325
- f_number: 1.8
- half_field_deg: 44.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.325 mm at
f/1.8, with a half field of 44.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04799 | air | stop |
| 2 | 1.68806 | 0.63764 | 1.544 / 56.09 | element 1, asphere |
| 3 | -37.93145 | 0.20745 | air | asphere |
| 4 | 37.9801 | 0.20339 | 1.642 / 22.46 | element 2, asphere |
| 5 | 4.76699 | 0.16198 | air | asphere |
| 6 | -0.94948 | 0.39462 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.68242 | 0.025 | air | asphere |
| 8 | 1.46476 | 0.57257 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.9057 | 0.28828 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.67999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -34.25515 | 7.257719E-01 | -2.910023E+00 | 7.983636E+00 | -1.52031E+01 | 1.678319E+01 | -9.669524E+00 | 0 |
| 3 | -0.00000000005223 | -6.178485E-01 | 1.974362E+00 | -1.184693E+01 | 3.474212E+01 | -4.821522E+01 | 2.702001E+01 | -2.64646E+00 |
| 4 | 0 | -1.614845E+00 | 7.960499E+00 | -6.078987E+01 | 2.33709E+02 | -4.392183E+02 | 4.015331E+02 | -1.436587E+02 |
| 5 | -0.191248 | -1.271938E+00 | 8.648249E+00 | -3.887624E+01 | 9.228729E+01 | -1.161396E+02 | 7.457293E+01 | -1.953453E+01 |
| 6 | -0.09247001 | 1.561938E-01 | 8.279597E+00 | -3.279096E+01 | 6.006395E+01 | -6.016423E+01 | 3.381283E+01 | -8.683174E+00 |
| 7 | -5.289811 | -1.169554E+00 | 5.036631E+00 | -1.205612E+01 | 1.525972E+01 | 5.602726E+00 | -5.549215E+01 | 8.417923E+01 |
| 8 | 0 | -1.097009E-01 | -1.137933E+00 | 3.525612E+00 | -6.538483E+00 | 7.65833E+00 | -5.707272E+00 | 2.616814E+00 |
| 9 | -3.909467 | -2.851778E-01 | 4.816995E-01 | -7.313012E-01 | 7.594586E-01 | -5.319986E-01 | 2.453402E-01 | -7.095585E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -5.397398E+01 | 1.264502E+01 |
| 8 | -6.692867E-01 | 7.26281E-02 |
| 9 | 1.160519E-02 | -8.164472E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.325 | mm | 0.0093 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.978 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.437 | mm | 0.0675 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.921 | mm | 0.0234 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.51132): patent computes f2 at its 555 nm reference
  wavelength while the indices are d-line values (ratio 0.9913 as at 555 nm).
