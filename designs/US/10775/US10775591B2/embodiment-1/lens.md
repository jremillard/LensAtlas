# Miniature camera lens, 6 elements, 4.317 mm, f/2

- lens: US10775591B2/embodiment-1
- source: US10775591B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.317
- f_number: 2
- half_field_deg: 39.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.317 mm at f/2, with a half field of
39.13 degrees.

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
- Half field: 39.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.253 | air | stop in the patent, stop |
| 2 | 1.979 | 0.398 | 1.603 / 38 | 1 in the patent, element 1, asphere |
| 3 | 4.142 | 0.049 | air | 2 in the patent, asphere |
| 4 | 4.269 | 0.572 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 14.174 | 0.039 | air | 4 in the patent, asphere |
| 6 | 5.04 | 0.212 | 1.639 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.505 | 0.258 | air | 6 in the patent, asphere |
| 8 | 8.832 | 0.598 | 1.7126 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -21.132 | 0.469 | air | 8 in the patent, asphere |
| 10 | -3.648 | 0.428 | 1.7 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -10.127 | 0.083 | air | 10 in the patent, asphere |
| 12 | 1.796 | 1.106 | 1.535 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.504 | 0.443 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.437 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10908 | -1.3273931E-02 | -4.123481E-03 | -1.6154393E-02 | 1.2874901E-02 | -9.590517E-03 | 5.341805E-03 | -1.56495E-03 |
| 3 | 8.3057 | -1.9887574E-02 | -4.7914929E-02 | 3.3152906E-02 | 3.979826E-03 | -1.2844918E-02 | 4.386869E-03 | -1.624811E-03 |
| 4 | 3.1173 | 1.7636272E-02 | -2.864024E-02 | 1.0855995E-02 | 4.2259331E-02 | -2.6004117E-02 | -1.181017E-03 | 1.552463E-03 |
| 5 | -334.05 | -2.6978303E-02 | 1.6256204E-02 | -1.3289862E-01 | 7.1619944E-02 | 1.5906124E-02 | -1.2895965E-02 | 1.413547E-03 |
| 6 | -1.0837 | -1.2942552E-01 | 4.397699E-03 | -3.9526002E-02 | -3.3832608E-02 | 8.7171571E-02 | -3.1610737E-02 | 2.170912E-03 |
| 7 | -10.324 | -1.6312967E-02 | 4.3631093E-02 | -1.2377733E-01 | 1.9239081E-01 | -1.3076901E-01 | 3.2511192E-02 | 1.555862E-03 |
| 8 | -60.269 | 2.412672E-03 | -2.0225455E-02 | 6.6197566E-02 | -5.7139411E-02 | -2.271239E-03 | 2.5841844E-02 | -1.0046787E-02 |
| 9 | -193.34 | 1.240779E-03 | -7.1161213E-02 | 1.2410994E-01 | -9.966686E-02 | 4.1094905E-02 | -6.645035E-03 | 6.8205E-05 |
| 10 | -30.106 | 1.3586523E-01 | -2.8557839E-01 | 3.9439862E-01 | -4.381572E-01 | 3.0509599E-01 | -1.1604537E-01 | 1.786082E-02 |
| 11 | -51.845 | -9.0462736E-02 | 2.1059454E-01 | -2.631281E-01 | 1.7438731E-01 | -6.5184192E-02 | 1.27E-02 | -9.94E-04 |
| 12 | -17.235 | -9.0462736E-02 | 3.0968983E-02 | -3.235635E-03 | 2.07724E-05 | 4.21E-05 | 1.99E-06 | -9.56E-07 |
| 13 | -5.2253 | -1.3742441E-01 | 1.5455856E-02 | -2.671038E-03 | 1.89104E-04 | 3.14E-06 | -6.63E-07 | -1.05E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.317 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.13 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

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
