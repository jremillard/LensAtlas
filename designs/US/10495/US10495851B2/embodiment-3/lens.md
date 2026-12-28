# Miniature camera lens, 6 elements, 4.027 mm, f/2.1

- lens: US10495851B2/embodiment-3
- source: US10495851B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.027
- f_number: 2.1
- half_field_deg: 36.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.027 mm at f/2.1, with a half field of
36.51 degrees.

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
- Half field: 36.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.6604 | 0.281 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.8653 | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.0215 | 0.552 | 1.5441 / 56.12 | 3 in the patent, element 2, asphere |
| 5 | -10.8241 | 0.564 | air | 4 in the patent, asphere |
| 6 | 6.7075 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.3108 | 0.138 | air | 6 in the patent, asphere |
| 8 | -4.8598 | 0.23 | 1.816 / 46.62 | 7 in the patent, element 4, asphere |
| 9 | -4.4689 | 0.256 | air | 8 in the patent, asphere |
| 10 | -2.427 | 1.135 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.0467 | 0.03 | air | 10 in the patent, asphere |
| 12 | 3.4948 | 0.911 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.0664 | 0.822 | air | 12 in the patent, asphere |
| 14 | infinity | 0.13 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.722 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6307 | -5.8401E-02 | 8.4395E-03 | -3.9532E-02 | 4.3144E-03 | 1.7113E-02 | -6.1345E-03 | -8.1344E-04 |
| 3 | -7.0675 | -3.8573E-02 | -5.084E-02 | 5.6481E-02 | -4.9781E-03 | -7.8516E-02 | 9.0339E-02 | -3.154E-02 |
| 4 | -6.1273 | -2.554E-02 | -1.0216E-02 | 1.1641E-01 | -6.3528E-02 | -2.7319E-02 | 4.4672E-02 | -1.3215E-02 |
| 5 | 96.682 | -4.5502E-02 | 6.4074E-02 | -8.8823E-02 | 9.1748E-02 | 6.659E-02 | -1.5664E-01 | 7.1146E-02 |
| 6 | 34.868 | -2.4595E-01 | -2.8993E-02 | 4.8335E-02 | 2.7993E-02 | -7.0918E-02 | 3.262E-02 | -1.6258E-02 |
| 7 | -2.3799 | -1.7868E-01 | -5.715E-03 | 2.4242E-02 | 7.265E-03 | -9.2961E-03 | -9.9497E-04 | 2.005E-03 |
| 8 | 0.063397 | 1.7877E-03 | -2.1879E-02 | 3.3984E-03 | 3.639E-03 | 2.5339E-04 | -3.089E-04 | 6.5166E-05 |
| 9 | -0.45897 | 4.1127E-04 | 7.4145E-03 | -1.9279E-03 | 7.7978E-04 | 1.1997E-03 | 6.5733E-05 | -9.5354E-04 |
| 10 | -0.92738 | 2.0842E-03 | 1.7411E-02 | -4.2539E-02 | 1.3754E-03 | 1.4846E-02 | 4.1775E-03 | -4.5861E-03 |
| 11 | -2.7447 | -8.0122E-02 | 2.1105E-02 | -7.8499E-03 | -3.1034E-04 | 4.5704E-05 | 2.3607E-04 | 1.4018E-05 |
| 12 | 0.049143 | -5.2747E-02 | 5.3284E-03 | 8.5676E-04 | -2.2932E-04 | -1.7528E-05 | 8.6659E-06 | -6.15E-07 |
| 13 | -4.4363 | -2.7467E-02 | 6.2915E-03 | -1.075E-03 | 1.0681E-04 | -3.6651E-06 | -3.0798E-07 | 2.7751E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.027 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.505 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
