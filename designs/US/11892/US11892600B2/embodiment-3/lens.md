# Miniature camera lens, 5 elements, 3.403 mm

- lens: US11892600B2/embodiment-3
- source: US11892600B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.403
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.403 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.532 | 0.498 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 5.626 | 0.058 | air | asphere |
| 3 | 201.854 | 0.213 | 1.661 / 20.53 | element 2, asphere |
| 4 | 6.313 | 0.229 | air | asphere |
| 5 | 3.313 | 0.305 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 3.449 | 0.405 | air | asphere |
| 7 | -5.062 | 0.438 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -1.459 | 0.613 | air | asphere |
| 9 | 1.038 | 0.227 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.62 | 0.513 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49568 | -4.4253E-02 | 1.8764E-02 | 7.5777E-02 | -6.418E+00 | 5.1227E+01 | -1.9434E+02 | 3.9078E+02 |
| 2 | -28.271 | -2.3682E-01 | 1.2926E+00 | -1.0892E+01 | 7.5413E+01 | -3.43E+02 | 9.3237E+02 | -1.4779E+03 |
| 3 | -180.01 | -1.7282E-01 | 9.4843E-01 | -8.6534E-01 | -7.6741E+00 | 4.5318E+01 | -1.5584E+02 | 3.2892E+02 |
| 4 | 8.8929 | -8.6372E-02 | 3.8808E-01 | 2.2298E+00 | -1.8204E+01 | 6.8637E+01 | -1.6746E+02 | 2.6059E+02 |
| 5 | -44.065 | -1.4633E-01 | -6.0441E-01 | 5.186E+00 | -2.5586E+01 | 7.8725E+01 | -1.5248E+02 | 1.7789E+02 |
| 6 | 5.894 | -2.3089E-01 | 1.0225E-01 | -8.8688E-01 | 4.2671E+00 | -1.1524E+01 | 1.8444E+01 | -1.7602E+01 |
| 7 | 9.3299 | -3.4219E-02 | 1.7427E-01 | -1.0534E+00 | 2.7058E+00 | -3.9534E+00 | 3.4876E+00 | -1.8456E+00 |
| 8 | -1.1759 | -2.3652E-02 | 1.2976E-01 | -3.1501E-01 | 4.1874E-01 | -2.8611E-01 | 1.185E-01 | -3.6458E-02 |
| 9 | -18.545 | -3.1935E-01 | 1.8869E-01 | -4.6907E-02 | -5.2067E-03 | 7.2134E-03 | -2.1828E-03 | 3.3006E-04 |
| 10 | -6.0179 | -1.6911E-01 | 1.0429E-01 | -4.0954E-02 | 9.1414E-03 | -7.0927E-04 | -1.7892E-04 | 5.4544E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.0142E+02 | 1.6506E+02 |
| 2 | 1.2693E+03 | -4.5862E+02 |
| 3 | -3.6661E+02 | 1.6352E+02 |
| 4 | -2.2855E+02 | 8.4691E+01 |
| 5 | -1.1361E+02 | 3.0454E+01 |
| 6 | 9.2414E+00 | -2.0255E+00 |
| 7 | 5.3321E-01 | -6.2642E-02 |
| 8 | 8.2135E-03 | -8.9828E-04 |
| 9 | -2.5578E-05 | 8.0808E-07 |
| 10 | -5.6776E-06 | 2.1645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.403 | mm | 0.0136 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
