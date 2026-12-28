# Miniature camera lens, 6 elements, 3.733 mm, f/2.03

- lens: US11209611B2/embodiment-2
- source: US11209611B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.733
- f_number: 2.03
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.733 mm at f/2.03, with a half field
of 40.8 degrees.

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
- Half field: 40.805 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.338 | 0.255 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.731 | 0.033 | air | 2 in the patent, asphere |
| 4 | 3.064 | 0.624 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.763 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.553 | 0.332 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.926 | 0.42 | air | 6 in the patent, asphere |
| 8 | -4.633 | 0.335 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -10.745 | 0.223 | air | 8 in the patent, asphere |
| 10 | -9.805 | 0.53 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.219 | 0.599 | air | 10 in the patent, asphere |
| 12 | -12.827 | 0.336 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.589 | 0.773 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.8853 | -6.2092E-02 | -1.5001E-01 | 2.1152E-01 | -5.47E-02 | -5.8307E-01 | 8.766E-01 | -3.8259E-01 |
| 3 | -0.15338 | -9.5298E-02 | -4.7502E-02 | -4.0168E-03 | -3.0629E-02 | 1.9676E-02 | 4.4363E-02 | -3.79E-02 |
| 4 | 4.5714 | 1.8769E-02 | 5.0178E-02 | -6.4702E-02 | 4.1753E-02 | 1.6851E-02 | -2.7134E-02 | 8.0862E-03 |
| 5 | 0.59814 | 9.8523E-03 | -2.0718E-02 | 5.405E-02 | 3.7532E-03 | -3.9206E-03 | -1.6768E-02 | 1.6745E-02 |
| 6 | 0 | -1.2346E-01 | -3.8428E-02 | -1.24E-03 | 1.197E-02 | 1.0118E-02 | -1.1331E-02 | 1.093E-02 |
| 7 | -6.0274 | 8.3712E-03 | -3.8981E-02 | 2.3652E-02 | 3.7516E-03 | 2.0542E-04 | -9.9248E-03 | 4.8641E-03 |
| 8 | -1.496 | -1.2136E-01 | 7.6473E-02 | 1.1444E-02 | -9.1784E-03 | -1.9067E-03 | 1.6361E-02 | -1.0987E-02 |
| 9 | 0 | -1.9334E-01 | 3.3874E-02 | 1.0988E-02 | -8.8436E-04 | -1.2974E-03 | 1.6568E-03 | 1.8603E-03 |
| 10 | -23.976 | -8.9967E-02 | -4.0077E-02 | 2.5999E-02 | 1.3918E-03 | -4.5843E-03 | -9.8617E-04 | 7.7752E-04 |
| 11 | -3.2991 | -4.4661E-02 | 2.2188E-02 | -2.3403E-03 | -1.4287E-03 | 4.167E-04 | 3.4857E-04 | -1.2378E-04 |
| 12 | 0 | -3.5594E-02 | 8.1666E-03 | -6.589E-04 | 3.0898E-05 | -1.2802E-06 | -1.1405E-07 | 1.4593E-08 |
| 13 | -7.7488 | -3.5374E-02 | 5.9503E-03 | -7.6318E-04 | 3.6738E-05 | -2.9972E-07 | -9.041E-08 | 1.1107E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.733 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.805 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
