# Miniature camera lens, 3 elements, 0.96 mm, f/2.239

- lens: US12535657B2/table-3
- source: US12535657B2
- example: Embodiment 2 (Table 3), in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- f_number: 2.239
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.96 mm at f/2.239, with a
half field of 59.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.1899 | 0.5272 | 1.55 / 56.1 | element 1, asphere |
| 2 | -5.1775 | 0.8942 | air | asphere |
| 3 | infinity | 0.0091 | air | stop in the patent, stop |
| 4 | 2.9022 | 1.0572 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -0.5157 | 0.1 | air | 4 in the patent, asphere |
| 6 | 1.4542 | 0.2334 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 0.6422 | 0.4815 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.52 / 64.2 | 7 in the patent |
| 9 | infinity | 0.3434 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.3514 | 0.37897 | -0.34393 | -0.34029 | 2.0987 | -4.2682 | 5.3508 | -4.6073 |
| 2 | 28.7371 | 1.0372 | -1.647 | 22.682 | -265.31 | 1574.6 | -4614.8 | 1767.7 |
| 4 | 35.4285 | 3.0879 | -1210.8 | 1.7454E+05 | -1.4203E+07 | 7.3334E+08 | -2.5635E+10 | 6.294E+11 |
| 5 | -0.4624 | 0.63671 | 20.8 | -617.18 | 9143.1 | -7.5087E+04 | 2.6773E+05 | 9.6618E+05 |
| 6 | -54.2403 | 1.4734 | -19.156 | -128.25 | 5793.9 | -7.8913E+04 | 6.4383E+05 | -3.5579E+06 |
| 7 | -2.9906 | -0.56084 | -10.7 | 153.8 | -1192.3 | 6201.5 | -2.3001E+04 | 6.2492E+04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.8254 | -1.2464 | 0.39266 | -0.086142 | 0.012487 | -0.0010733 | 4.1319E-05 |
| 2 | 3.7674E+04 | -1.5373E+05 | 3.2058E+05 | -4.0812E+05 | 3.1981E+05 | -1.4225E+05 | 2.755E+04 |
| 4 | -1.1062E+13 | 1.3986E+14 | -1.2614E+15 | 7.9125E+15 | -3.2767E+16 | 8.0445E+16 | -8.8562E+16 |
| 5 | -1.7206E+07 | 1.0159E+08 | -3.5331E+08 | 7.8376E+08 | -1.0943E+09 | 8.8003E+08 | -3.116E+08 |
| 6 | 1.3913E+07 | -3.9046E+07 | 7.827E+07 | -1.0945E+08 | 1.0145E+08 | -5.6003E+07 | 1.3936E+07 |
| 7 | -1.2568E+05 | 1.8674E+05 | -2.0214E+05 | 1.5472E+05 | -7.9228E+04 | 2.4316E+04 | -3377.4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.025 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 1.55 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. The calculated focal length is therefore 0.939 mm,
  not the printed 0.96 mm; with the usual third decimals of these plastics the difference gets
  smaller.
- F-number: calculated from the printed product of image height and F-number, 3.47 mm, and the image
  height 1.55 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first aspheric terms were missing here. The table is now complete, from the text of the
  patent. K is used as printed.
