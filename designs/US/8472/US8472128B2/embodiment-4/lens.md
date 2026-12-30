# Miniature camera lens, 6 elements, 3.09 mm, f/2.6

- lens: US8472128B2/embodiment-4
- source: US8472128B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.09 mm at f/2.6, with a
half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.021 | air | stop |
| 2 | 3.8844 | 0.456 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.9422 | 0.134 | air | asphere |
| 4 | 5.8113 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.61917 | 0.396 | air | asphere |
| 6 | -109.6825 | 0.539 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.8163 | 0.15 | air | asphere |
| 8 | -2.29882 | 0.384 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.12943 | 0.12 | air | asphere |
| 10 | -1.59185 | 0.28 | 1.53 / 55.8 | element 5, asphere |
| 11 | -1.84931 | 0.1 | air | asphere |
| 12 | 1.49432 | 0.478 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.76945 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20 | -6.1144E-02 | -1.81835E-01 | 1.15774E-01 | -5.68531E-01 | 3.69395E-01 | -8.68706E-02 |
| 3 | -10.975 | -1.47262E-01 | -1.49279E-01 | 2.47893E-02 | 4.63826E-02 | -1.87289E-01 | 4.59846E-02 |
| 4 | 3 | -5.02689E-02 | -1.37441E-01 | 3.66561E-01 | -7.67419E-01 | 1.02656E+00 | -5.07837E-01 |
| 5 | -8.31888 | 2.21456E-02 | -8.53743E-02 | 1.56738E-01 | -3.29701E-01 | 3.51493E-01 | -1.28533E-01 |
| 6 | 3 | -1.29568E-01 | -1.28011E-02 | 2.72663E-01 | -3.10029E-01 | 1.20615E-01 | 0 |
| 7 | -4.61144 | -5.609E-02 | -1.19069E-01 | 9.2115E-02 | -7.74412E-02 | 3.43378E-02 | 0 |
| 8 | -20 | 4.67698E-02 | 8.72886E-03 | -2.33486E-01 | 2.81228E-01 | -1.8018E-01 | 4.71001E-02 |
| 9 | -1.24742 | 8.36925E-02 | -1.16014E-02 | 2.09376E-02 | 1.01303E-02 | -5.90154E-03 | 0 |
| 10 | -0.794805 | 4.43272E-02 | 2.99618E-02 | 2.24467E-04 | -9.24605E-04 | -1.4559E-04 | 0 |
| 11 | -15.0534 | 5.22559E-03 | 9.60853E-02 | -1.26445E-01 | 6.41841E-02 | -1.74858E-02 | 2.41138E-03 |
| 12 | -1 | -2.20772E-01 | 4.36909E-02 | 8.89819E-03 | -7.61184E-03 | -5.97696E-04 | 5.6439E-04 |
| 13 | -3.09699 | -1.13849E-01 | 4.37944E-02 | -1.22963E-02 | 1.82717E-03 | -2.08042E-04 | 1.70313E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0020 mm, and at least 0.1042 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
