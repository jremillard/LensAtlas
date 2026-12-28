# Miniature camera lens, 6 elements, 3.715 mm, f/2.31

- lens: US11867883B2/table-1
- source: US11867883B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.715
- f_number: 2.31
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.715 mm at f/2.31, with a
half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.31 | 0.454 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 4.852 | 0.118 | air | 2 in the patent, asphere |
| 4 | 49.636 | 0.214 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.427 | 0.179 | air | 4 in the patent, asphere |
| 6 | 10.257 | 0.241 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 7.667 | 0.147 | air | 6 in the patent, asphere |
| 8 | 3.328 | 0.23 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 4.048 | 0.486 | air | 8 in the patent, asphere |
| 10 | 6.824 | 0.361 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -3.404 | 0.539 | air | 10 in the patent, asphere |
| 12 | 29.375 | 0.35 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.352 | 0.2 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.519 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.59619 | 4.2137E-02 | -1.3221E-03 | 2.5597E-01 | -1.4891E+00 | 5.807E+00 | -1.3816E+01 | 1.9573E+01 |
| 3 | 27.639 | -9.7133E-02 | -2.2484E-02 | 5.4513E-01 | -4.4872E+00 | 2.1232E+01 | -5.8697E+01 | 9.3178E+01 |
| 4 | 99.5 | -1.0548E-01 | 5.2655E-03 | 1.4793E+00 | -8.8806E+00 | 3.4213E+01 | -8.4145E+01 | 1.2516E+02 |
| 5 | -8.7297 | -4.5531E-02 | 4.7396E-01 | -3.4602E+00 | 2.1774E+01 | -8.672E+01 | 2.2011E+02 | -3.4628E+02 |
| 6 | 61.462 | -1.7006E-01 | 9.4067E-01 | -8.2894E+00 | 4.2323E+01 | -1.4951E+02 | 3.5285E+02 | -5.2873E+02 |
| 7 | 17.251 | -4.1544E-01 | 1.9036E+00 | -8.5877E+00 | 2.6132E+01 | -5.7873E+01 | 8.9275E+01 | -9.1345E+01 |
| 8 | 8.7515 | -7.6016E-01 | 1.7911E+00 | -4.5088E+00 | 8.7667E+00 | -1.3408E+01 | 1.5331E+01 | -1.327E+01 |
| 9 | 6.0309 | -5.9624E-01 | 1.0067E+00 | -1.6768E+00 | 1.7261E+00 | -7.6761E-02 | -2.691E+00 | 3.9343E+00 |
| 10 | -43.801 | -1.0676E-01 | -1.1524E-01 | 5.2653E-01 | -1.1259E+00 | 1.3818E+00 | -1.1276E+00 | 5.7058E-01 |
| 11 | -3.9751 | -3.889E-02 | -1.7291E-02 | 1.5514E-01 | -1.2285E-01 | -8.5929E-02 | 1.5431E-01 | -7.8908E-02 |
| 12 | -82.109 | -6.0106E-01 | 6.7746E-01 | -4.3588E-01 | 1.8042E-01 | -4.9E-02 | 8.6804E-03 | -9.6727E-04 |
| 13 | -10.555 | -2.4448E-01 | 2.2173E-01 | -1.2812E-01 | 4.7635E-02 | -1.1491E-02 | 1.753E-03 | -1.59E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.5167E+01 | 5.0841E+00 |
| 3 | -7.7927E+01 | 2.6869E+01 |
| 4 | -1.0029E+02 | 3.2801E+01 |
| 5 | 3.0937E+02 | -1.1919E+02 |
| 6 | 4.5283E+02 | -1.6618E+02 |
| 7 | 5.641E+01 | -1.5638E+01 |
| 8 | 8.4439E+00 | -2.7934E+00 |
| 9 | -2.4338E+00 | 5.6793E-01 |
| 10 | -1.532E-01 | 1.6294E-02 |
| 11 | 1.7884E-02 | -1.5437E-03 |
| 12 | 6.1629E-05 | -1.7135E-06 |
| 13 | 7.537E-06 | -1.3322E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.715 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
