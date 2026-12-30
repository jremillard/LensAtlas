# Camera lens, 6 elements, 15 mm

- lens: US12663615B2/example-2
- source: US12663615B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 15 mm.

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
| 1 | 4.9489607 | 2 | 1.537 / 55.7 | element 1, asphere |
| 2 | -556.8638 | 0.05 | air | asphere |
| 3 | 35.489609 | 0.65 | 1.646 / 23.5 | element 2, asphere |
| 4 | 4.8058549 | 1.5 | air | asphere |
| 5 | 4.0957987 | 0.722 | 1.679 / 19.2 | element 3, asphere |
| 6 | 4.4080644 | 0.3 | air | asphere |
| 7 | 4.9340121 | 0.614 | 1.537 / 55.7 | element 4, asphere |
| 8 | 6.8575524 | 0.5 | air | asphere |
| 9 | 6.794379 | 0.775 | 1.646 / 23.5 | element 5, asphere |
| 10 | 7.0017622 | 3.797 | air | asphere |
| 11 | 5.0156608 | 0.8 | 1.537 / 55.7 | element 6, asphere |
| 12 | 4.0457338 | 3 | air | asphere |
| 13 | infinity | 0.21 | 1.519 / 64.2 |  |
| 14 | infinity | 0.813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.67258 | 1.5128E-05 | -1.5868E-05 | -1.0719E-06 | -4.0847E-08 | -1.5147E-09 | -2.8803E-11 | 4.5059E-12 |
| 2 | -99 | 2.2191E-04 | -7.7041E-06 | -9.8215E-07 | -9.5109E-08 | -4.2905E-09 | -1.9582E-10 | -2.7803E-11 |
| 3 | 97.498 | -6.5288E-05 | 1.6242E-05 | -9.0232E-07 | -1.28E-07 | -1.3036E-08 | -8.6113E-10 | -3.7076E-11 |
| 4 | 0 | -1.1672E-03 | -5.8934E-05 | 2.7014E-07 | 1.9644E-07 | -1.227E-08 | -4.2051E-09 | -7.5074E-10 |
| 5 | 0 | -5.5861E-04 | -4.6455E-05 | -1.8291E-08 | 3.587E-07 | 2.9772E-08 | 6.5213E-09 | 5.2618E-10 |
| 6 | -0.07552 | -8.1068E-04 | -2.2661E-05 | -1.9193E-06 | 2.5331E-08 | 1.9633E-07 | 4.5778E-08 | 4.1697E-09 |
| 7 | 0.26498 | -9.9991E-04 | 8.299E-05 | 1.3755E-05 | 4.8742E-06 | 5.884E-07 | 6.6712E-08 | 6.4327E-09 |
| 8 | -0.92638 | -3.6957E-04 | 7.668E-05 | 3.2877E-05 | 6.5958E-06 | 4.2469E-07 | 5.1166E-08 | 5.9823E-09 |
| 9 | -2.5736 | -1.9038E-03 | -6.8259E-05 | -3.0848E-06 | -4.1405E-06 | -6.8348E-07 | -3.2432E-08 | 4.1342E-09 |
| 10 | 1.0281 | -1.3893E-03 | 2.0829E-04 | -3.7592E-05 | -6.7933E-06 | 2.3833E-07 | 6.8499E-09 | -4.1045E-09 |
| 11 | -8.3714 | -4.0396E-03 | -1.1804E-04 | 1.1598E-05 | 4.8391E-07 | -1.5465E-08 | -3.7533E-09 | 1.3933E-14 |
| 12 | -5.0382 | -4.6693E-03 | 1.7996E-05 | 7.6129E-06 | 1.3341E-08 | -2.4877E-08 | -9.9716E-10 | 1.9553E-10 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.5468E-13 | 2.5397E-14 |
| 2 | 1.8389E-12 | 1.6251E-13 |
| 3 | 3.6135E-13 | 3.2132E-13 |
| 4 | -5.5324E-11 | 1.1687E-11 |
| 5 | 2.0863E-11 | -1.7045E-11 |
| 6 | -1.7698E-10 | -2.1568E-10 |
| 7 | 2.0057E-10 | -3.2966E-10 |
| 8 | 4.6032E-11 | -1.1904E-10 |
| 9 | 1.9997E-09 | -1.4404E-10 |
| 10 | 2.2852E-09 | -1.1245E-10 |
| 11 | -3.0871E-12 | 8.2208E-13 |
| 12 | -1.107E-11 | 2.8425E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.0001 | mm | 0.06 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
