# Miniature camera lens, 5 elements, 3.302 mm, f/2

- lens: US9933599B2/embodiment-4
- source: US9933599B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.302
- f_number: 2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.302 mm at
f/2, with a half field of 41 degrees.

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
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.161867 | air | stop |
| 2 | 1.80786 | 0.52999 | 1.565 / 58 | element 1, asphere |
| 3 | 7.15281 | 0.41146 | air | asphere |
| 4 | 352.7484 | 0.232991 | 1.65 / 21.4 | element 2, asphere |
| 5 | 55.26001 | 0.258446 | air | asphere |
| 6 | -0.87521 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -0.82497 | 0.05 | air | asphere |
| 8 | -3.829 | 0.84826 | 1.565 / 58 | element 4, asphere |
| 9 | -0.95714 | 0.201017 | air | asphere |
| 10 | 58.67035 | 0.204213 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.0379 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.813624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.281593 | -2.79991E-02 | 2.58265E-02 | -1.21427E-01 | 7.19618E-02 | 2.98613E-02 | -8.59443E-02 |
| 3 | 13.531242 | -5.63955E-02 | -1.01766E-01 | 5.23808E-02 | -3.86362E-02 | -1.10876E-01 | 9.45287E-02 |
| 4 | 50 | -1.78047E-01 | -1.74148E-01 | -1.17752E-01 | 1.52523E-01 | 3.1991E-02 | -4.8071E-03 |
| 5 | 50 | -5.80677E-02 | -2.05319E-01 | 6.03216E-02 | -6.6341E-03 | -7.88853E-02 | 6.85303E-02 |
| 6 | -2.421851 | -5.95658E-02 | 2.51302E-01 | -7.96404E-02 | -1.02609E-01 | -1.03601E-02 | 5.4891E-02 |
| 7 | -2.431151 | -1.77838E-02 | 1.07957E-01 | 9.14892E-02 | -4.24449E-02 | -6.38369E-02 | 4.11383E-02 |
| 8 | -1.323876 | 9.79154E-02 | -1.05483E-02 | -2.23733E-02 | 2.70102E-03 | 5.53148E-03 | -1.41786E-03 |
| 9 | -3.750761 | -2.43981E-02 | -2.5222E-03 | 2.3209E-02 | -4.67818E-03 | -3.89556E-03 | 1.20332E-03 |
| 10 | -50 | -3.9311E-02 | -4.62775E-02 | 1.39746E-02 | 1.82907E-03 | -5.28503E-04 | -2.82404E-04 |
| 11 | -6.354715 | -8.00998E-02 | 1.07123E-02 | -8.23911E-04 | 6.24709E-06 | -9.15167E-06 | -5.64816E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.30197 | mm | 0.0132 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.12078 | mm | 0.033 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100.001 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.51111 | mm | 0.0681 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.03421 | mm | 0.0163 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.7313 | mm | 0.0139 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -100.839), `f_element3` (calculated 8.60902):
  patent's element focal length is at the 555 nm reference; the printed index 1.65 is the d-line
  value.
