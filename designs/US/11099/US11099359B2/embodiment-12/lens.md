# Miniature camera lens, 5 elements, 3.91 mm

- lens: US11099359B2/embodiment-12
- source: US11099359B2
- example: Embodiment 12, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 12 aspheric surfaces. The focal length is 3.91 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4001 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4487 | 0.6521 | 1.546 / 54.11 | element 1, asphere |
| 2 | 7.785 | 0.0713 | air | asphere |
| 3 | 7.0338 | 0.2323 | 1.666 / 20.37 | element 2, asphere |
| 4 | 2.8739 | 0.3033 | air | asphere |
| 5 | 15.7983 | 0.3212 | 1.546 / 54.11 | element 3, asphere |
| 6 | 12.0765 | 0.108 | air | asphere |
| 7 | infinity | 0.3149 | 1.645 / 23.53 | asphere |
| 8 | infinity | 0.369 | air | asphere |
| 9 | 15.4856 | 0.5699 | 1.546 / 54.11 | element 4, asphere |
| 10 | -1.2299 | 0.1781 | air | asphere |
| 11 | -2.9158 | 0.4 | 1.536 / 55.87 | element 5, asphere |
| 12 | 1.3866 | 0.5275 | air | asphere |
| 13 | infinity | 0.25 | 1.517 / 64.17 |  |
| 14 | infinity | 0.2924 | air |  |
| 15 | infinity | 0.000325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.2857 | 9.1199E-02 | -1.3433E-02 | 5.7278E-02 | -1.5869E-01 | 2.1103E-01 | -1.4755E-01 | 3.374E-02 |
| 2 | -4.1744 | -1.3572E-01 | 2.3288E-01 | -2.5033E-01 | 7.0492E-02 | 8.0011E-02 | -7.5693E-02 | 1.5822E-02 |
| 3 | -6.0495 | -1.7574E-01 | 4.5132E-01 | -5.2126E-01 | 3.5975E-01 | -7.977E-02 | 0 | 0 |
| 4 | 0.4371 | -7.4586E-02 | 3.394E-01 | -4.7318E-01 | 6.7963E-01 | -6.725E-01 | 4.1565E-01 | 0 |
| 5 | -94.5164 | -1.1547E-01 | -6.6846E-02 | 2.0301E-01 | -7.6406E-01 | 1.2172E+00 | -1.1329E+00 | 5.1203E-01 |
| 6 | -99 | -1.8617E-01 | 2.5376E-01 | -9.742E-01 | 1.8911E+00 | -2.1466E+00 | 1.3487E+00 | -3.4388E-01 |
| 7 | -2.4111 | -2.5968E-01 | 3.2906E-01 | -8.2417E-01 | 1.3576E+00 | -1.0613E+00 | 3.8464E-01 | -5.2262E-02 |
| 8 | 0 | -2.1125E-01 | 2.5201E-01 | -5.4641E-01 | 7.7782E-01 | -5.3579E-01 | 1.7565E-01 | -2.2271E-02 |
| 9 | -42.3597 | -5.9096E-03 | 7.0711E-02 | -1.4738E-01 | 8.7074E-02 | -2.999E-02 | 7.031E-03 | -7.7523E-04 |
| 10 | -7.4806 | -3.9257E-02 | 2.3025E-01 | -2.4717E-01 | 1.1115E-01 | -2.4727E-02 | 2.6647E-03 | -1.0881E-04 |
| 11 | -1.7909 | -6.2928E-02 | 2.3043E-02 | 1.7791E-03 | -1.6015E-03 | 2.3086E-04 | -9.6478E-06 | -1.5011E-07 |
| 12 | -10.6207 | -1.0357E-01 | 5.5949E-02 | -2.4943E-02 | 7.442E-03 | -1.3638E-03 | 1.3441E-04 | -5.3449E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | lens table of Embodiment 12 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | lens table of Embodiment 12 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.44 | mm | 0.0595 | printed | lens table of Embodiment 12 in text.md |
| f_element3 | focal length of element 3 in air |  | -96.75 | mm | 0.774 | printed | lens table of Embodiment 12 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.11 | mm | 0.0169 | printed | lens table of Embodiment 12 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.69 | mm | 0.0135 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
