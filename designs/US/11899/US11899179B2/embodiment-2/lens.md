# Miniature camera lens, 6 elements, 2.88 mm, f/3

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
- f_number: 3
- half_field_deg: 77.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/3, with a
half field of 77.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.2867 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.4 degrees.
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
| 1 | -96.5817 | 0.00046477 | -1.4732e-06 | -1.2465e-07 | 2.6262e-09 | -2.3574e-11 | 1.0263e-13 | -1.7716e-16 |
| 2 | -3.7245 | 0.0028727 | -4.1367e-05 | 1.0726e-05 | -7.1957e-07 | -3.3464e-09 | 1.052e-09 | -1.6584e-11 |
| 3 | -1.5484 | -0.0034715 | 0.0013273 | -0.00018236 | 1.5866e-05 | -1.0631e-06 | 4.9736e-08 | -1.0246e-09 |
| 4 | -2.8751 | 0.003464 | 0.0025343 | -0.0005726 | -2.0901e-05 | 4.4465e-05 | -8.3579e-06 | 5.6071e-07 |
| 5 | 26.1832 | -0.0031203 | 0.0031269 | -0.0048854 | 0.0036211 | -0.0016301 | 0.0003945 | -4.0152e-05 |
| 6 | -1.637 | -0.0065522 | 0.0038981 | -0.0010261 | 0.00016508 | -5.8831e-06 | -1.6502e-06 | 1.422e-07 |
| 7 | 99 | -0.012615 | 0.0046649 | -0.0010699 | 0.00015681 | -1.3624e-05 | 6.5289e-07 | -1.387e-08 |
| 8 | -0.5593 | 0.00092053 | -0.0012354 | 0.00014267 | 1.5942e-05 | -5.8686e-06 | 5.1816e-07 | -1.472e-08 |
| 9 | -12.9992 | -0.0010335 | -0.0016705 | 0.00029537 | -1.5387e-05 | -1.5565e-06 | 1.8989e-07 | -5.2145e-09 |
| 10 | 6.7961 | -0.0048205 | 1.4503e-06 | 6.1457e-05 | -6.9807e-06 | 3.4977e-07 | -8.4279e-09 | 7.9235e-11 |
| 11 | -0.6521 | -0.0037033 | 0.00014538 | -2.6611e-05 | 1.652e-06 | -4.6468e-08 | 6.2417e-10 | -3.2837e-12 |
| 12 | -2.228 | 0.021485 | -0.0020199 | 0.00010511 | -3.3319e-06 | 6.3021e-08 | -6.5304e-10 | 2.8439e-12 |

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
