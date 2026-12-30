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
- The patent prints 1 + K. The table below has K.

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
| 1 | -9.2838 | -1.7574E-02 | 3.3035E-01 | -2.9492E+00 | 1.104E+01 | -2.3336E+01 | 2.4989E+01 | -1.0522E+01 |
| 2 | -100 | -8.1625E-02 | -2.5537E-01 | 9.0482E-01 | -2.3311E+00 | -2.009E+00 | 1.6267E+01 | -1.6322E+01 |
| 4 | 9.4816 | -2.6423E-01 | -1.019E+00 | 5.6133E+00 | -2.3102E+01 | 5.4163E+01 | -7.2204E+01 | 3.9439E+01 |
| 5 | -23.0515 | 4.3667E-02 | -1.0278E+00 | 3.1098E+00 | -6.5571E+00 | 8.0865E+00 | -5.5926E+00 | 1.6E+00 |
| 6 | 64.1468 | 1.7251E-01 | -6.2926E-01 | 1.3522E+00 | -1.9263E+00 | 1.5941E+00 | -6.7047E-01 | 1.0875E-01 |
| 7 | -12.3318 | -1.6741E-01 | -6.7333E-01 | 1.2506E+00 | -1.1062E+00 | 4.1943E-01 | 2.4434E-02 | -3.608E-02 |
| 8 | -3.669 | -1.1269E-02 | 5.7896E-03 | -2.0235E-01 | 2.7019E-01 | -2.4347E-01 | 1.1217E-01 | -1.8631E-02 |
| 9 | -8.6163 | 2.2415E-01 | -4.2546E-01 | 2.704E-01 | -1.287E-01 | 6.1007E-02 | -1.8561E-02 | 2.251E-03 |
| 10 | -8.1532 | 1.3171E-01 | -1.9108E-01 | -1.7884E-01 | 3.189E-01 | -1.6516E-01 | 3.7771E-02 | -3.291E-03 |
| 11 | -16.204 | 2.4723E-01 | 1.1356E-01 | -4.6369E-01 | 3.6301E-01 | -1.3105E-01 | 2.3018E-02 | -1.5918E-03 |
| 12 | -1.7019 | 6.0326E-02 | -8.7112E-02 | 1.1821E-01 | -5.8787E-02 | 1.3598E-02 | -1.4486E-03 | 5.3399E-05 |
| 13 | -24.6449 | 9.4238E-03 | -5.5112E-02 | 3.0137E-02 | -5.0002E-03 | -4.5751E-04 | 2.1785E-04 | -1.7383E-05 |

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
