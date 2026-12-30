# Miniature camera lens, 7 elements, 6.1 mm, f/1.88

- lens: US11867880B2/example-7
- source: US11867880B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 1.88
- half_field_deg: 44.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.1 mm at f/1.88, with a half field
of 44.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.6517 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3071 | 0.8872 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.2842 | 0.0808 | air | asphere |
| 3 | 11.2802 | 0.3 | 1.68 / 19.2 | element 2, asphere |
| 4 | 5.3797 | 0.4179 | air | asphere |
| 5 | -38.1262 | 0.3 | 1.68 / 19.2 | element 3, asphere |
| 6 | 71.6593 | 0.1152 | air | asphere |
| 7 | 16.341 | 0.4543 | 1.55 / 56.1 | element 4, asphere |
| 8 | 700 | 0.5577 | air | asphere |
| 9 | 7.619 | 0.45 | 1.57 / 37.3 | element 5, asphere |
| 10 | 7.2693 | 0.5695 | air | asphere |
| 11 | 3.4909 | 0.6572 | 1.55 / 56.1 | element 6, asphere |
| 12 | 26.7866 | 0.9663 | air | asphere |
| 13 | -2.4262 | 0.5655 | 1.54 / 55.7 | element 7, asphere |
| 14 | 25.0652 | 0.1836 | air | asphere |
| 15 | infinity | 0.21 | 1.51 / 64.2 |  |
| 16 | infinity | 0.3848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0622 | 4.6413E-04 | 0.0026141 | -0.0034738 | 0.0025956 | -6.824E-04 | -3.7524E-04 | 3.3468E-04 |
| 2 | -31.8419 | -0.019217 | 0.010182 | 0.014436 | -0.034874 | 0.036627 | -0.023042 | 0.0087239 |
| 3 | 23.5365 | -0.026508 | 0.024452 | 0.0070762 | -0.035434 | 0.043648 | -0.030693 | 0.012983 |
| 4 | 2.4344 | -0.0031104 | 0.010193 | 0.02564 | -0.073084 | 0.1009 | -0.0845 | 0.043068 |
| 5 | 99 | -0.028212 | 0.018972 | -0.03463 | 0.042671 | -0.035871 | 0.019073 | -0.0059096 |
| 6 | -99 | -0.047416 | 0.053464 | -0.078413 | 0.088784 | -0.071626 | 0.040114 | -0.014723 |
| 7 | -99 | -0.058826 | 0.061106 | -0.096183 | 0.11431 | -0.1008 | 0.061493 | -0.024218 |
| 8 | 99 | -0.044836 | 0.024313 | -0.026309 | 0.01694 | -0.0067531 | 8.7058E-04 | 4.3898E-04 |
| 9 | -32.6517 | -0.057739 | 0.023713 | -0.0085196 | -2.5302E-04 | 0.0011548 | -3.6504E-04 | 3.4067E-05 |
| 10 | -34.4458 | -0.075055 | 0.030133 | -0.011357 | 0.003141 | -7.2214E-04 | 1.5841E-04 | -2.5338E-05 |
| 11 | -1 | -0.028854 | -0.001895 | 0.0017685 | -6.5785E-04 | 1.3304E-04 | -1.4668E-05 | 8.9146E-07 |
| 12 | 2.7003 | 0.011802 | -0.012701 | 0.0042365 | -9.0173E-04 | 1.283E-04 | -1.1771E-05 | 6.5954E-07 |
| 13 | -3.5156 | -0.020975 | 5.6114E-05 | 0.0016178 | -3.4886E-04 | 3.6357E-05 | -2.2124E-06 | 8.0623E-08 |
| 14 | 25.0583 | -0.013186 | 0.0012591 | 7.6555E-05 | -4.1974E-05 | 5.4278E-06 | -3.6727E-07 | 1.4189E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.8531E-05 | 1.0225E-05 |
| 2 | -0.0018237 | 1.6148E-04 |
| 3 | -0.0030321 | 3.0095E-04 |
| 4 | -0.012196 | 0.0014751 |
| 5 | 9.6248E-04 | -6.5265E-05 |
| 6 | 0.0032503 | -3.2698E-04 |
| 7 | 0.0054881 | -5.3387E-04 |
| 8 | -2.0505E-04 | 2.6587E-05 |
| 9 | 3.2997E-06 | -5.6041E-07 |
| 10 | 2.2285E-06 | -7.9057E-08 |
| 11 | -2.779E-08 | 3.1723E-10 |
| 12 | -2.0419E-08 | 2.6694E-10 |
| 13 | -1.6413E-09 | 1.4423E-11 |
| 14 | -2.9469E-10 | 2.5367E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.1 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 6.04 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. The calculated focal length is therefore 6.004 mm,
  not the printed 6.10 mm; with the usual third decimals of these plastics the difference gets
  smaller.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
