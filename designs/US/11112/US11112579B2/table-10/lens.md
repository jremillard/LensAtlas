# Camera lens, 4 elements, 12.43 mm

- lens: US11112579B2/table-10
- source: US11112579B2
- example: Table 10, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.43
- f_number: not given
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens assembly". It has 4
elements and 8 aspheric surfaces. The focal length is 12.43 mm, with a half field of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.653 | air | 0 in the patent, stop |
| 2 | 4.0663 | 2.1197 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -31.8743 | 0.0483 | air | 2 in the patent, asphere |
| 4 | -12.245 | 2.5456 | 1.656 / 21.52 | 3 in the patent, element 2, asphere |
| 5 | 35.8546 | 0.0678 | air | 4 in the patent, asphere |
| 6 | 8.7858 | 1.01 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 9.9413 | 1.2179 | air | 6 in the patent, asphere |
| 8 | 22.0526 | 1.0523 | 1.546 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | 5.9053 | 0.6274 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 3.631 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4715 | -6.9929E-04 | -2.6008E-04 | 5.8927E-06 | -6.5022E-06 | 0 | 0 |
| 3 | -96.9039 | -1.2074E-03 | -1.1305E-03 | 1.3988E-04 | -7.8622E-06 | 0 | 0 |
| 4 | -28.8472 | 2.7431E-03 | -4.5763E-04 | 9.6079E-05 | -3.8713E-06 | 0 | 0 |
| 5 | 45.3025 | -2.893E-02 | 2.6648E-02 | -7.0799E-03 | 6.6678E-04 | 0 | 0 |
| 6 | -7.2186 | -5.5932E-02 | 3.8146E-02 | -1.0291E-02 | 9.8777E-04 | 0 | 0 |
| 7 | 18.8341 | -3.3314E-02 | 1.0221E-02 | -2.7824E-03 | 2.7229E-04 | 0 | 0 |
| 8 | 96.3169 | -4.9298E-02 | 3.5203E-03 | -1.7875E-04 | -2.1692E-04 | 6.608E-06 | 9.2997E-06 |
| 9 | 6.1947 | -3.8349E-02 | 3.0474E-03 | 6.2855E-04 | -5.6109E-04 | 1.3101E-04 | -1.2095E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.43 | mm | 0.0497 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
