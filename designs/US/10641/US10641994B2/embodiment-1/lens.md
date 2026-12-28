# Miniature camera lens, 6 elements, 4.202 mm, f/1.9

- lens: US10641994B2/embodiment-1
- source: US10641994B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.202
- f_number: 1.9
- half_field_deg: 39.89
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.202 mm at f/1.9, with a half field of
39.89 degrees.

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
- Half field: 39.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.278 | air | stop in the patent, stop |
| 2 | 1.992 | 0.382 | 1.6511 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.288 | 0.061 | air | 2 in the patent, asphere |
| 4 | 5.072 | 0.659 | 1.7086 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 45.142 | 0.031 | air | 4 in the patent, asphere |
| 6 | 6.29 | 0.238 | 1.6699 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.622 | 0.227 | air | 6 in the patent, asphere |
| 8 | 9.917 | 0.408 | 1.5219 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -9.758 | 0.393 | air | 8 in the patent, asphere |
| 10 | -4.041 | 0.442 | 1.6474 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -8.596 | 0.334 | air | 10 in the patent, asphere |
| 12 | 1.124 | 0.676 | 1.5245 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.996 | 0.583 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.578 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20487 | -1.2699579E-02 | 4.490503E-03 | -1.3420136E-02 | 1.4132451E-02 | -9.848587E-03 | 3.749456E-03 | -1.18E-03 |
| 3 | 3.2231 | -2.5317599E-02 | -4.599961E-02 | 4.1794925E-02 | 5.534923E-03 | -1.3680201E-02 | 3.180828E-03 | -1.664806E-03 |
| 4 | -2.2947 | 1.3549238E-02 | -3.7500252E-02 | 7.753872E-03 | 4.4344906E-02 | -2.3352281E-02 | -1.247479E-03 | -3.00186E-04 |
| 5 | 1237.7 | -1.4458108E-02 | 9.874294E-03 | -1.2871615E-01 | 7.4560721E-02 | 1.4941845E-02 | -1.4564226E-02 | 3.14232E-04 |
| 6 | 9.547 | -1.2031665E-01 | 3.368659E-03 | -3.6451854E-02 | -3.1611557E-02 | 8.6958597E-02 | -3.1155906E-02 | 1.48439E-04 |
| 7 | -14.071 | -1.1981133E-02 | 3.6659744E-02 | -1.2741003E-01 | 1.9526705E-01 | -1.3051287E-01 | 3.2506586E-02 | 9.68243E-04 |
| 8 | -6.8579 | -2.8635757E-02 | -1.4751433E-02 | 7.3048534E-02 | -5.5654106E-02 | -4.54053E-04 | 2.6E-02 | -1.3E-02 |
| 9 | 25.428 | -2.1844476E-02 | -6.4267304E-02 | 1.3062447E-01 | -9.7046987E-02 | 4.1572652E-02 | -7.31E-03 | -1.2E-04 |
| 10 | -55.502 | 1.1051273E-01 | -2.9096806E-01 | 3.9525808E-01 | -4.3805505E-01 | 3.05E-01 | -1.16E-01 | 1.81E-02 |
| 11 | -132.13 | -1.0211335E-01 | 2.0686057E-01 | -2.6252897E-01 | 1.75E-01 | -6.52E-02 | 1.27E-02 | -9.87E-04 |
| 12 | -6.3227 | -1.0211335E-01 | 2.9131537E-02 | -3.475991E-03 | 4.20321E-05 | 4.70367E-05 | 2.78E-06 | -1.04E-06 |
| 13 | -4.7982 | -1.3192204E-01 | 1.6838296E-02 | -2.659274E-03 | 1.88E-04 | 2.71E-06 | -7.77E-07 | 1.12E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.202 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.89 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
