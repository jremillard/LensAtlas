# Miniature camera lens, 6 elements, 5.88 mm

- lens: US11644649B2/table-29
- source: US11644649B2
- example: Table 29, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.23925 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6876 | 0.8242 | 1.55 / 56.1 | element 1, asphere |
| 2 | 119.2281 | 0.03 | air | asphere |
| 3 | 6.3234 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1685 | 0.3337 | air | asphere |
| 5 | 2.2113 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 6 | 2.1353 | 0.4785 | air | asphere |
| 7 | -8.5036 | 0.3238 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.9775 | 0.899 | air | asphere |
| 9 | -2.517 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.7787 | 0.8469 | air | asphere |
| 11 | -2.8349 | 0.188 | 1.55 / 56.1 | element 6, asphere |
| 12 | -13.1118 | 0.3779 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3781 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0587 | -2.7886E-03 | -3.3967E-03 | 2.3869E-03 | 4.1333E-03 | -1.071E-02 | 6.5592E-03 | -1.3826E-03 |
| 2 | 99 | -3.3428E-02 | 1.6582E-01 | -3.6048E-01 | 4.2642E-01 | -2.7333E-01 | 8.9771E-02 | -1.1919E-02 |
| 3 | 10.4572 | -6.7983E-02 | 1.995E-01 | -4.0651E-01 | 5.0872E-01 | -3.132E-01 | 7.9458E-02 | -3.7975E-03 |
| 4 | 0.0514 | -4.0752E-02 | 1.0347E-01 | -2.0807E-01 | 5.2314E-01 | -5.7495E-01 | 3.9187E-01 | -1.4321E-01 |
| 5 | -0.2391 | -5.8896E-02 | -1.41E-02 | 2.2755E-01 | -2.3721E-01 | 4.7904E-01 | -5.1711E-01 | 1.9075E-01 |
| 6 | 0.2905 | -5.9838E-02 | -3.1427E-02 | 3.1046E-01 | -5.0639E-01 | 9.3694E-01 | -8.6918E-01 | 3.0455E-01 |
| 7 | -26.3893 | -2.6361E-02 | -2.4802E-02 | 5.0872E-03 | 9.0472E-03 | 8.1373E-02 | -1.3803E-01 | 6.4164E-02 |
| 8 | 3.023 | -1.3557E-02 | -3.1356E-02 | 2.6269E-02 | -1.0057E-01 | 2.2236E-01 | -2.1842E-01 | 7.9468E-02 |
| 9 | 3.0693 | 4.7887E-02 | -2.163E-01 | 1.0809E-01 | 7.2765E-02 | -2.0034E-01 | 1.4711E-01 | -3.0779E-02 |
| 10 | 2.1295 | 9.0525E-02 | -2.1704E-01 | 1.9143E-01 | -1.1743E-01 | 4.803E-02 | -7.5756E-03 | -2.293E-04 |
| 11 | -0.4165 | -1.6458E-03 | 5.6664E-03 | -5.1422E-03 | 3.5937E-03 | -9.8724E-04 | 1.295E-04 | -7.4019E-06 |
| 12 | -50.591 | -7.018E-02 | 3.4466E-02 | -2.1261E-02 | 1.0294E-02 | -3.0012E-03 | 4.6854E-04 | -2.9708E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.0235 | printed | lens table of Table 29 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | lens table of Table 29 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.03 | mm | 0.0402 | printed | lens table of Table 29 in text.md |
| f_element3 | focal length of element 3 in air |  | -149.99 | mm | 1.2 | printed | lens table of Table 29 in text.md |
| f_element4 | focal length of element 4 in air |  | 11.16 | mm | 0.0893 | printed | lens table of Table 29 in text.md |
| f_element5 | focal length of element 5 in air |  | -20.49 | mm | 0.164 | printed | lens table of Table 29 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.21 | mm | 0.0497 | printed | lens table of Table 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -5785.59), `f_element5` (calculated -14.5662), `f_element6` (calculated -6.61917). The patent
  means something else, or the number was misread.
