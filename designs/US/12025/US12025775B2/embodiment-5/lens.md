# Miniature camera lens, 6 elements, 2.32 mm

- lens: US12025775B2/embodiment-5
- source: US12025775B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: not given
- half_field_deg: 52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.32 mm, with a half field of 52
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
- Half field: 52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4334 | 0.2897 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.5783 | 0.0664 | air | asphere |
| 3 | infinity | 0.2857 | air | stop in the patent, stop |
| 4 | 3.8555 | 0.2038 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.9402 | 0.0937 | air | 4 in the patent, asphere |
| 6 | -36.4859 | 0.7661 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -7.3504 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.1857 | 0.2 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 1.1044 | 0.128 | air | 8 in the patent, asphere |
| 10 | 1.3205 | 0.4114 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.0118 | 0.3926 | air | 10 in the patent, asphere |
| 12 | -1.763 | 0.27 | 1.67 / 20.4 | 11 in the patent, element 6, asphere |
| 13 | 2.2104 | 0.3011 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.2838 | -0.017574 | 0.33035 | -2.9492 | 11.04 | -23.336 | 24.989 | -10.522 |
| 2 | -99 | -0.081625 | -0.25537 | 0.90482 | -2.3311 | -2.009 | 16.267 | -16.322 |
| 4 | 10.4816 | -0.26423 | -1.019 | 5.6133 | -23.102 | 54.163 | -72.204 | 39.439 |
| 5 | -22.0515 | 0.043667 | -1.0278 | 3.1098 | -6.5571 | 8.0865 | -5.5926 | 1.6 |
| 6 | 65.1468 | 0.17251 | -0.62926 | 1.3522 | -1.9263 | 1.5941 | -0.67047 | 0.10875 |
| 7 | -11.3318 | -0.16741 | -0.67333 | 1.2506 | -1.1062 | 0.41943 | 0.024434 | -0.03608 |
| 8 | -2.669 | -0.011269 | 0.0057896 | -0.20235 | 0.27019 | -0.24347 | 0.11217 | -0.018631 |
| 9 | -7.6163 | 0.22415 | -0.42546 | 0.2704 | -0.1287 | 0.061007 | -0.018561 | 0.002251 |
| 10 | -7.1532 | 0.13171 | -0.19108 | -0.17884 | 0.3189 | -0.16516 | 0.037771 | -0.003291 |
| 11 | -15.204 | 0.24723 | 0.11356 | -0.46369 | 0.36301 | -0.13105 | 0.023018 | -0.0015918 |
| 12 | -0.7019 | 0.060326 | -0.087112 | 0.11821 | -0.058787 | 0.013598 | -0.0014486 | 5.3399E-05 |
| 13 | -23.6449 | 0.0094238 | -0.055112 | 0.030137 | -0.0050002 | -4.5751E-04 | 2.1785E-04 | -1.7383E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
