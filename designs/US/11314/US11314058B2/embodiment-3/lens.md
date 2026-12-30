# Miniature camera lens, 6 elements, 3.682 mm, f/1.87

- lens: US11314058B2/embodiment-3
- source: US11314058B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.682
- f_number: 1.87
- half_field_deg: 38.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−++−refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.682 mm at f/1.87, with a half field of 38.34 degrees.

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
- Half field: 38.345 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.352 | air | stop in the patent, stop |
| 2 | 1.597 | 0.613 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.879 | 0.055 | air | 2 in the patent, asphere |
| 4 | 1.506 | 0.211 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.421 | 0.201 | air | 4 in the patent, asphere |
| 6 | 4.001 | 0.512 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.574 | 0.038 | air | 6 in the patent, asphere |
| 8 | 3.343 | 0.349 | 1.5456 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | -52.68 | 0.445 | air | 8 in the patent, asphere |
| 10 | 3.411 | 0.331 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -96.768 | 0.385 | air | 10 in the patent, asphere |
| 12 | 3.365 | 0.632 | 1.5456 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.256 | 0.352 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.357 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.68169 | -2.6687E-02 | 3.8814E-02 | -1.4874E-01 | 2.8506E-01 | -3.0349E-01 | 1.643E-01 | -3.2775E-02 |
| 3 | -19.591 | -1.092E-01 | 2.2385E-01 | -2.7841E-01 | 3.9313E-01 | -2.3557E-01 | -6.0795E-02 | 6.3847E-02 |
| 4 | -3.9507 | -4.2002E-01 | 5.2151E-01 | -2.6899E-01 | 1.9983E-03 | 6.6495E-02 | -1.4965E-01 | 6.1894E-02 |
| 5 | -1.3004 | -2.1086E-01 | 3.0377E-01 | -4.4812E-01 | 1.2461E+00 | -2.2951E+00 | 1.9484E+00 | -6.8145E-01 |
| 6 | 4.3786 | -7.5869E-02 | -1.5462E-02 | 1.4771E-01 | -8.0782E-01 | 1.4875E+00 | -1.2881E+00 | 4.1805E-01 |
| 7 | -55.084 | -3.5342E-01 | -1.2681E-01 | 1.4421E+00 | -2.624E+00 | 2.3266E+00 | -1.0519E+00 | 2.3512E-01 |
| 8 | 3.6641 | -6.4642E-01 | 4.3062E-01 | 1.3081E-01 | 4.383E-01 | -1.7067E+00 | 1.6131E+00 | -4.938E-01 |
| 9 | 2131.9 | -2.5607E-01 | 4.9029E-02 | 3.074E-01 | -3.926E-01 | 1.9469E-01 | -5.1616E-02 | 7.0299E-03 |
| 10 | -24.424 | -4.7813E-03 | -1.5339E-01 | -6.626E-02 | 3.2886E-01 | -3.1417E-01 | 1.3104E-01 | -2.0374E-02 |
| 11 | 3039.2 | -7.9992E-02 | -1.1564E-02 | -8.466E-02 | 1.4421E-01 | -7.4729E-02 | 1.6086E-02 | -1.1308E-03 |
| 12 | -44.178 | -3.0259E-01 | 1.274E-01 | 2.0487E-03 | -1.4468E-02 | 4.0874E-03 | -4.1891E-04 | 1.4819E-06 |
| 13 | -4.6893 | -1.7311E-01 | 1.1665E-01 | -4.9926E-02 | 1.3688E-02 | -2.355E-03 | 2.3111E-04 | -9.8535E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.682 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.345 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but all 4 materials are known glasses or
  plastics that have this index at 555 nm, and none fits the d line. For example, 1.5183 is the
  glass or plastic with 1.51680 at the d line. So the line named in the patent is probably wrong. It
  is kept here as printed.
