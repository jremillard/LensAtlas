# Miniature camera lens, 6 elements, 2.73 mm, f/2.2

- lens: US8743477B2/embodiment-8
- source: US8743477B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.2
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.73 mm at f/2.2, with a
half field of 43.5 degrees.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.043 | air | stop |
| 2 | 2.188 | 0.22 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.557 | 0.115 | air | asphere |
| 4 | 1.451 | 0.449 | 1.53 / 55.8 | element 2, asphere |
| 5 | 3.934 | 0.175 | air | asphere |
| 6 | 1.708 | 0.382 | 1.514 / 56.8 | element 3, asphere |
| 7 | 7.389 | 0.34 | air | asphere |
| 8 | -0.922 | 0.24 | 1.608 / 25.7 | element 4, asphere |
| 9 | -2.309 | 0.04 | air | asphere |
| 10 | 3.292 | 0.749 | 1.514 / 56.8 | element 5, asphere |
| 11 | -1.078 | 0.035 | air | asphere |
| 12 | 1.493 | 0.461 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.649 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -19.042 | -4.6603E-02 | 1.3098E-01 | -1.3747E-01 | -1.5392E+00 | 3.7166E+00 | -2.7522E+00 |
| 3 | 0.45724 | -5.2865E-01 | 7.8106E-01 | -1.1086E+00 | -5.1631E-02 | 6.6949E-01 | -3.4243E-01 |
| 4 | -3.1155 | -2.7417E-01 | 7.658E-01 | -1.1506E+00 | -7.5379E-01 | 3.689E+00 | -3.3569E+00 |
| 5 | -28.817 | -3.1153E-01 | 3.192E-01 | -3.9156E-01 | 2.9347E-01 | -2.7082E-01 | 4.4876E-02 |
| 6 | -5.8749 | -1.7716E-01 | -6.929E-02 | -7.8192E-02 | -8.146E-02 | 2.1187E-01 | -5.2461E-02 |
| 7 | -27.982 | 5.5453E-03 | -2.4177E-01 | -1.0013E-02 | -9.0262E-03 | 7.039E-02 | -6.3066E-03 |
| 8 | -1.2151 | 4.4987E-01 | -7.9829E-01 | 1.0768E+00 | -1.0118E+00 | 5.7814E-01 | -1.366E-01 |
| 9 | -0.16234 | 1.4394E-01 | -2.3187E-01 | 3.442E-01 | -2.5432E-01 | 1.0178E-01 | -1.7554E-02 |
| 10 | -9.5199 | -1.8347E-01 | 2.0193E-01 | -1.0937E-01 | 1.1732E-02 | 7.0583E-03 | -2.1035E-03 |
| 11 | -3.8164 | -3.9202E-02 | -1.1033E-02 | 1.07E-01 | -8.4735E-02 | 2.5549E-02 | -2.6502E-03 |
| 12 | -13.477 | -1.3772E-01 | 4.596E-02 | -5.2988E-03 | 4.6737E-05 | 1.3749E-05 | 3.9169E-07 |
| 13 | -3.707 | -8.9434E-02 | 3.1112E-02 | -7.1786E-03 | 8.8687E-04 | -3.9331E-05 | -7.6764E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
