# Miniature camera lens, 3 elements, 3.97 mm

- lens: US11194125B2/table-7
- source: US11194125B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.97 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: 0.4539 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9733 | 0.6158 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.1060 | 0.706 | air | asphere |
| 3 | -2.2847 | 0.24 | 1.62 / 23.5 | element 2, asphere |
| 4 | -101.0950 | 0.6129 | air | asphere |
| 5 | -5.2282 | 0.31 | 1.53 / 55.8 | element 3, asphere |
| 6 | -100.5508 | 0.4059 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.172 | 1.0229E-02 | 3.2835E-02 | -7.8157E-02 | 2.0314E-01 | 6.7879E-01 | -4.5194E+00 | 1.0374E+01 | -1.1039E+01 | 4.6803E+00 |
| 2 | 10.3044 | 1.4488E-02 | -7.886E-02 | 7.5269E-01 | -4.7719E+00 | 1.8486E+01 | -4.5306E+01 | 6.8136E+01 | -5.7281E+01 | 2.0726E+01 |
| 3 | -92.7617 | -8.4271E-01 | 7.9031E+00 | -8.5539E+01 | 7.3987E+02 | -4.8072E+03 | 2.0907E+04 | -5.582E+04 | 7.9951E+04 | -4.4546E+04 |
| 4 | -38.65 | 4.7174E-01 | 6.1824E-01 | -1.5468E+01 | 1.8084E+02 | -1.3921E+03 | 6.8242E+03 | -2.0468E+04 | 3.4131E+04 | -2.4183E+04 |
| 5 | -30.9441 | 4.3473E-02 | -2.0655E-01 | 1.7419E+00 | -8.1405E+00 | 2.3664E+01 | -4.1896E+01 | 4.3834E+01 | -2.4857E+01 | 5.8834E+00 |
| 6 | -99 | -4.4013E-02 | -1.6813E-01 | 7.4294E-01 | -2.5475E+00 | 5.4657E+00 | -7.0315E+00 | 5.2374E+00 | -2.0555E+00 | 3.2601E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0407 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (3.936 mm) can differ a little from the printed one.
- Three terms are misprinted: A12 of surface 3 (printed -1.8072E+03, used -4.8072E+03), A14 of
  surface 2 (printed -1.5306E+01, used -4.5306E+01) and A14 of surface 5 (printed -1.1896E+01, used
  -4.1896E+01). The digit 4 was read as 1. As printed the rays do not meet; with these they meet
  within about 10 micrometers inside 85 percent of the aperture.
