# Miniature camera lens, 4 elements, 7.86 mm, f/2.7

- lens: US8891178B2/embodiment-7
- source: US8891178B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.86
- f_number: 2.7
- half_field_deg: 20.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 7.86 mm at f/2.7, with a half field of 20.1
degrees.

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
- Half field: 20.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9272 | 0.671 | 1.53 | element 1, asphere |
| 2 | 42.9824 | 0.029 | air | asphere |
| 3 | infinity | 0.686 | air | stop |
| 4 | -1.15585 | 0.35 | 1.53 | element 2, asphere |
| 5 | -14.6551 | 0.262 | air | asphere |
| 6 | 1.51791 | 2.2 | 1.53 | element 3, asphere |
| 7 | -2.40375 | 0.445 | air | asphere |
| 8 | -1.85695 | 2.2 | 1.608 | element 4, asphere |
| 9 | -5.5303 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.55 | 1.51 |  |
| 13 | infinity | 1.746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -10 | 1.94354E-02 | -7.71529E-03 | 2.0036E-03 | -7.78438E-04 | 0 | 0 |
| 2 | -1 | 6.11851E-03 | -8.06933E-03 | 4.73672E-03 | -3.40461E-03 | 6.07414E-04 | 0 |
| 4 | -5.1536 | 4.36719E-02 | -2.09675E-02 | 5.19662E-03 | -1.45177E-03 | 1.50006E-04 | 4.99339E-05 |
| 5 | -10 | 6.44087E-02 | -2.54729E-02 | 5.876E-03 | -1.03071E-03 | 2.05641E-04 | -1.99953E-05 |
| 6 | -6.7692 | 1.20157E-02 | -3.79559E-03 | 6.409E-04 | -1.03255E-04 | 0 | 0 |
| 7 | -4.10448 | -1.27502E-02 | 5.2458E-03 | -1.03416E-03 | 4.59849E-05 | 0 | 0 |
| 8 | -2.50093 | 6.45199E-03 | 1.25111E-03 | -4.98841E-04 | 5.72713E-05 | 0 | 0 |
| 9 | -1 | 1.00477E-02 | -4.1718E-04 | 8.74516E-06 | 9.09433E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.86 | mm | 0.0314 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.11 | mm | 0.0649 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers.
- No Abbe numbers are printed.
