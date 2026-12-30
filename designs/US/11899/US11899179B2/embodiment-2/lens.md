# Miniature camera lens, 6 elements, 2.88 mm

- lens: US11899179B2/embodiment-2
- source: US11899179B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.2867 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.0598 | 1.3956 | 1.54 / 55.6 | element 1, asphere |
| 2 | 2.7827 | 2.8256 | air | asphere |
| 3 | 4.0447 | 2.288 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.9708 | 2.1736 | air | asphere |
| 5 | 9.893 | 2.6373 | 1.55 / 56.1 | element 3, asphere |
| 6 | -4.908 | 0.472 | air | asphere |
| 7 | -226.5752 | 2.65 | 1.53 / 66.2 | element 4, asphere |
| 8 | -4.33 | 0.05 | air | asphere |
| 9 | -6.08 | 0.8 | 1.67 / 20.3 | element 5, asphere |
| 10 | 19.6642 | 1.9943 | air | asphere |
| 11 | 4.4758 | 2.5051 | 1.54 / 55.6 | element 6, asphere |
| 12 | -5.6397 | 0.5417 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 64.2 |  |
| 14 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -96.5817 | 4.6477E-04 | -1.4732E-06 | -1.2465E-07 | 2.6262E-09 | 0 | 1.0263E-13 | -1.7716E-16 |
| 2 | -3.7245 | 2.8727E-03 | -4.1367E-05 | 1.0726E-05 | -7.1957E-07 | -3.3464E-09 | 1.052E-09 | -1.6584E-11 |
| 3 | -1.5484 | -3.4715E-03 | 1.3273E-03 | -1.8236E-04 | 1.5866E-05 | -1.0631E-06 | 4.9736E-08 | -1.0246E-09 |
| 4 | -2.8751 | 3.464E-03 | 2.5343E-03 | -5.726E-04 | -2.0901E-05 | 4.4465E-05 | -8.3579E-06 | 5.6071E-07 |
| 5 | 26.1832 | -3.1203E-03 | 3.1269E-03 | -4.8854E-03 | 3.6211E-03 | -1.6301E-03 | 3.945E-04 | -4.0152E-05 |
| 6 | -1.637 | -6.5522E-03 | 3.8981E-03 | -1.0261E-03 | 1.6508E-04 | -5.8831E-06 | -1.6502E-06 | 1.422E-07 |
| 7 | 99 | -1.2615E-02 | 4.6649E-03 | -1.0699E-03 | 1.5681E-04 | -1.3624E-05 | 6.5289E-07 | -1.387E-08 |
| 8 | -0.5593 | 9.2053E-04 | -1.2354E-03 | 1.4267E-04 | 1.5942E-05 | -5.8686E-06 | 5.1816E-07 | -1.472E-08 |
| 9 | -12.9992 | -1.0335E-03 | -1.6705E-03 | 2.9537E-04 | -1.5387E-05 | -1.5565E-06 | 1.8989E-07 | -5.2145E-09 |
| 10 | 6.7961 | -4.8205E-03 | 1.4503E-06 | 6.1457E-05 | -6.9807E-06 | 3.4977E-07 | -8.4279E-09 | 7.9235E-11 |
| 11 | -0.6521 | -3.7033E-03 | 1.4538E-04 | -2.6611E-05 | 1.652E-06 | -4.6468E-08 | 6.2417E-10 | -3.2837E-12 |
| 12 | -2.228 | 2.1485E-02 | -2.0199E-03 | 1.0511E-04 | -3.3319E-06 | 6.3021E-08 | -6.5304E-10 | 2.8439E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
