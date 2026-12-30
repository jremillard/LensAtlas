# Wide-angle lens, 4 elements, 2.11 mm

- lens: US11073678B2/table-25
- source: US11073678B2
- example: Table 25, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- half_field_deg: 49.11
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.11 mm, with a half field of 49.11
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2332 | 0.5355 | 1.65 / 23.5 | element 1, asphere |
| 2 | -3.7103 | 0.6298 | air | asphere |
| 3 | infinity | 0.1068 | air | stop |
| 4 | -6.3529 | 0.6046 | 1.55 / 56.1 | element 2, asphere |
| 5 | -1.6261 | 0.4843 | air | asphere |
| 6 | -1.1909 | 0.6905 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.6731 | 0.05 | air | asphere |
| 8 | 1.5238 | 0.4702 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.6943 | 0.4267 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.8651 | 5.364E-02 | -2.4023E-02 | 7.056E-03 | -1.1209E-03 | 7.1056E-05 | 0 | 0 |
| 2 | -35.6501 | 2.792E-02 | -2.2006E-02 | 1.1429E-02 | -3.2859E-03 | 4.6181E-04 | -2.4094E-05 | 0 |
| 4 | 18.9364 | -1.22E-01 | 3.3876E-01 | -2.0485E+00 | 4.3005E+00 | -5.7356E+00 | 5.146E+00 | 0 |
| 5 | 0 | 2.2352E-02 | -5.0852E-01 | 3.2277E+00 | -1.0985E+01 | 2.0356E+01 | -2.0225E+01 | 8.16E+00 |
| 6 | 0 | 2.3449E-01 | -2.7867E-01 | 2.9778E-01 | 2.2E-01 | -4.7241E-01 | 2.8089E-01 | -6.0781E-02 |
| 7 | -1.8616 | 1.1179E-01 | -6.9193E-01 | 1.1772E+00 | -1.2014E+00 | 7.0601E-01 | -1.6416E-01 | 0 |
| 8 | -1.2418 | -2.4249E-01 | 6.9167E-02 | 9.6543E-03 | -2.4487E-02 | 9.8264E-03 | -1.2282E-03 | 0 |
| 9 | -4.5296 | -9.8944E-02 | 3.4574E-02 | -1.0581E-02 | 1.5575E-03 | -9.1089E-05 | 1.7772E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.0261 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.11 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.112 mm and the rays meet; with
  the printed ones it is 2.09 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
