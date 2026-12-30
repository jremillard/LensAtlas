# Miniature camera lens, 7 elements, 4.76 mm, f/1.38

- lens: US12117671B2/embodiment-1
- source: US12117671B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.38
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Camera lens group". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.76 mm at f/1.38, with a half field of
40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.6095 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4602 | 0.9847 | 1.55 / 56.11 | element 1, asphere |
| 2 | 12.4182 | 0.0565 | air | asphere |
| 3 | 3.8343 | 0.255 | 1.68 / 19.25 | element 2, asphere |
| 4 | 2.7601 | 0.5472 | air | asphere |
| 5 | 10.4414 | 0.255 | 1.68 / 19.25 | element 3, asphere |
| 6 | 5.6102 | 0.0488 | air | asphere |
| 7 | 10.9591 | 0.5747 | 1.55 / 56.11 | element 4, asphere |
| 8 | -570.1747 | 0.2733 | air | asphere |
| 9 | 6.1878 | 0.454 | 1.57 / 37.31 | element 5, asphere |
| 10 | 3.6924 | 0.1893 | air | asphere |
| 11 | 1.6691 | 0.4626 | 1.55 / 56.11 | element 6, asphere |
| 12 | 7.6282 | 0.6861 | air | asphere |
| 13 | 4.5181 | 0.445 | 1.55 / 56.11 | element 7, asphere |
| 14 | 1.4869 | 0.3953 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.17 | plate |
| 16 | infinity | 0.4623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0479 | -2.0471E-03 | 5.739E-03 | -9.834E-03 | 9.219E-03 | -5.0839E-03 | 1.5124E-03 | -1.8012E-04 | -1.4091E-05 | 3.9261E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6.1769 | -1.0167E-01 | 2.1113E-01 | -2.9298E-01 | 2.7945E-01 | -1.8257E-01 | 7.958E-02 | -2.2066E-02 | 3.5137E-03 | -2.4422E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.493 | -1.4546E-01 | 2.2518E-01 | -2.6441E-01 | 1.9165E-01 | -5.0516E-02 | -4.3929E-02 | 5.1312E-02 | -2.3228E-02 | 5.1959E-03 | -4.7146E-04 | 0 | 0 | 0 | 0 |
| 4 | 0.5728 | -6.6532E-02 | 2.8268E-02 | 1.2063E-01 | -4.193E-01 | 6.7939E-01 | -6.5789E-01 | 3.95E-01 | -1.4289E-01 | 2.8161E-02 | -2.2596E-03 | 0 | 0 | 0 | 0 |
| 5 | -4.4423 | -6.0433E-02 | 3.4264E-02 | -9.1004E-02 | 1.1137E-01 | -5.6285E-02 | -5.226E-02 | 1.0353E-01 | -6.9673E-02 | 2.2312E-02 | -2.8393E-03 | 0 | 0 | 0 | 0 |
| 6 | -0.9652 | -7.2925E-02 | 7.8297E-02 | -2.2205E-01 | 4.2436E-01 | -5.4514E-01 | 4.4676E-01 | -2.2402E-01 | 6.482E-02 | -9.4645E-03 | 4.7631E-04 | 0 | 0 | 0 | 0 |
| 7 | -1.687 | -4.72E-02 | 7.2515E-02 | -2.2827E-01 | 4.7065E-01 | -6.1908E-01 | 5.1401E-01 | -2.5982E-01 | 7.3636E-02 | -8.8482E-03 | -3.7353E-04 | 1.387E-04 | 0 | 0 | 0 |
| 8 | 99 | -4.7389E-02 | 9.9312E-03 | 2.0593E-02 | -6.6959E-02 | 6.8284E-03 | 2.0168E-01 | -3.9062E-01 | 3.8831E-01 | -2.386E-01 | 9.4025E-02 | -2.3219E-02 | 3.279E-03 | -2.0232E-04 | 0 |
| 9 | 2.0101 | -1.1744E-01 | 2.0724E-01 | -4.1435E-01 | 6.9258E-01 | -9.0363E-01 | 8.6637E-01 | -5.9878E-01 | 2.9531E-01 | -1.0234E-01 | 2.4209E-02 | -3.6936E-03 | 3.216E-04 | -1.1014E-05 | -1.5348E-07 |
| 10 | -8.6443 | -2.722E-01 | 3.0606E-01 | -3.2966E-01 | 2.9884E-01 | -2.1596E-01 | 1.1932E-01 | -4.9282E-02 | 1.4843E-02 | -3.1097E-03 | 4.1633E-04 | -2.9063E-05 | 1.0978E-07 | 1.1598E-07 | -4.9943E-09 |
| 11 | -0.9246 | -1.4702E-01 | 1.2231E-01 | -1.0596E-01 | 6.1174E-02 | -2.4792E-02 | 6.7814E-03 | -1.2409E-03 | 1.5759E-04 | -1.4405E-05 | 8.8942E-07 | -2.7044E-08 | 0 | 0 | 0 |
| 12 | -3.4968 | 4.4107E-02 | -1.2574E-02 | -1.6227E-02 | 1.3459E-02 | -5.3079E-03 | 1.0516E-03 | -3.6627E-06 | -4.9254E-05 | 1.1866E-05 | -1.3599E-06 | 7.9899E-08 | -1.9352E-09 | 0 | 0 |
| 13 | -4.4629 | -3.0172E-01 | 1.7184E-01 | -7.4359E-02 | 2.3365E-02 | -3.4252E-03 | -4.8657E-04 | 3.5151E-04 | -8.2044E-05 | 1.1172E-05 | -9.6595E-07 | 5.2487E-08 | -1.6432E-09 | 2.2686E-11 | 0 |
| 14 | -0.8596 | -3.2148E-01 | 2.2015E-01 | -1.2794E-01 | 5.6647E-02 | -1.8512E-02 | 4.4235E-03 | -7.7011E-04 | 9.7075E-05 | -8.7368E-06 | 5.4612E-07 | -2.2494E-08 | 5.4847E-10 | -5.9936E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.081 | printed | table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 4.69 mm and the patent prints 4.76. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.570, 1.678), taken from the printed focal lengths of the single lenses, it is 4.758 mm.
- Real rays at 60 % of the aperture meet within 1.3 micrometers up to 50 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
