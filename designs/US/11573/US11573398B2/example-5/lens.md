# Miniature camera lens, 6 elements, 5.5 mm

- lens: US11573398B2/example-5
- source: US11573398B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.5 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6283 | air | 0 in the patent, stop |
| 2 | 1.9349 | 0.9175 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.8064 | 0.1035 | air | 2 in the patent, asphere |
| 4 | 11.2023 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.2379 | 0.372 | air | 4 in the patent, asphere |
| 6 | 29.6129 | 0.4062 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2411.5654 | 0.3216 | air | 6 in the patent, asphere |
| 8 | -844.5684 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 69.5992 | 0.5194 | air | 8 in the patent, asphere |
| 10 | 14.3111 | 0.7969 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.1975 | 0.4704 | air | 10 in the patent, asphere |
| 12 | -1.35 | 0.4992 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -46.9527 | 0.6312 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2968 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0789 | -6.6847E-05 | -6.7733E-03 | 2.5174E-02 | -5.0044E-02 | 5.8073E-02 | -4.0869E-02 | 1.7003E-02 |
| 3 | -96.8411 | -2.6749E-02 | 1.7583E-02 | 5.02E-02 | -1.4247E-01 | 1.8617E-01 | -1.4448E-01 | 6.6657E-02 |
| 4 | 60.1234 | -7.4267E-02 | 9.3361E-02 | -6.7006E-02 | 6.8385E-02 | -1.0288E-01 | 1.1076E-01 | -6.9465E-02 |
| 5 | 2.7237 | -3.3908E-02 | 2.9874E-02 | 2.1081E-01 | -8.5797E-01 | 1.8736E+00 | -2.4905E+00 | 1.9829E+00 |
| 6 | -28.1724 | -6.3461E-02 | -1.5614E-02 | 1.9107E-01 | -7.5238E-01 | 1.5827E+00 | -2.0089E+00 | 1.5283E+00 |
| 7 | -99 | -8.1341E-02 | 4.593E-02 | -7.59E-02 | 7.5137E-02 | -4.6638E-02 | 5.2489E-03 | 1.4885E-02 |
| 8 | -99 | -1.2318E-01 | 9.8355E-02 | -1.6876E-01 | 2.3856E-01 | -2.439E-01 | 1.6692E-01 | -7.1487E-02 |
| 9 | 0 | -1.1763E-01 | 8.3308E-02 | -9.9563E-02 | 9.6737E-02 | -6.5152E-02 | 2.933E-02 | -8.23E-03 |
| 10 | -75.7666 | -4.8204E-02 | 1.6355E-03 | 4.7023E-03 | -8.6459E-03 | 5.207E-03 | -1.5284E-03 | 2.0879E-04 |
| 11 | -0.8032 | 1.8105E-02 | -1.9108E-02 | 1.8349E-02 | -1.173E-02 | 4.6834E-03 | -1.1102E-03 | 1.5272E-04 |
| 12 | -3.0447 | -3.2924E-02 | 9.0991E-03 | -2.8884E-04 | 1.1643E-04 | -8.8681E-05 | 1.8501E-05 | -1.8111E-06 |
| 13 | 98 | 1.3434E-02 | -1.5067E-02 | 6.5366E-03 | -1.8045E-03 | 3.1883E-04 | -3.5952E-05 | 2.4859E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.8381E-03 | 3.5442E-04 |
| 3 | -1.6817E-02 | 1.7805E-03 |
| 4 | 2.3313E-02 | -3.2449E-03 |
| 5 | -8.6506E-01 | 1.5918E-01 |
| 6 | -6.4412E-01 | 1.16E-01 |
| 7 | -1.0356E-02 | 2.2754E-03 |
| 8 | 1.7279E-02 | -1.8008E-03 |
| 9 | 1.2938E-03 | -8.7255E-05 |
| 10 | -5.7128E-06 | -8.4875E-07 |
| 11 | -1.1341E-05 | 3.5362E-07 |
| 12 | 8.803E-08 | -1.7254E-09 |
| 13 | -9.5111E-08 | 1.5296E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.12 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.407 mm and the patent prints 5.5. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
