# Miniature camera lens, 5 elements, 5.48 mm

- lens: US11372208B2/table-10
- source: US11372208B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.48 mm, with a half field of 30.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4436 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4260 | 0.6486 | 1.55 / 56.1 | element 1, asphere |
| 2 | 14.9620 | 0.2431 | air | asphere |
| 3 | -4.8389 | 0.23 | 1.64 / 23.5 | element 2, asphere |
| 4 | 6.2099 | 0.3868 | air | asphere |
| 5 | 65.8742 | 0.2466 | 1.67 / 20.4 | element 3, asphere |
| 6 | -16.7642 | 1.1064 | air | asphere |
| 7 | 2.8838 | 0.3174 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.7797 | 0.4498 | air | asphere |
| 9 | 7.5085 | 0.6551 | 1.64 / 23.5 | element 5, asphere |
| 10 | 5.5986 | 0.1362 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.413 | 4.1168E-01 | -7.3665E-01 | 1.7487E+00 | -3.5538E+00 | 5.5163E+00 | -5.968E+00 | 4.1859E+00 | -1.6995E+00 | 3.0346E-01 |
| 2 | 5.7434 | -1.0317E-02 | 7.2165E-02 | -3.4916E-01 | 1.2846E+00 | -3.051E+00 | 4.6162E+00 | -4.2951E+00 | 2.2432E+00 | -5.033E-01 |
| 3 | -2.5186 | 1.3172E-02 | 7.2797E-02 | 2.094E-01 | -1.3656E+00 | 3.5371E+00 | -5.2542E+00 | 4.5733E+00 | -2.1455E+00 | 4.0801E-01 |
| 4 | -73.3485 | 5.07E-02 | 2.0417E-01 | -5.4719E-01 | 1.8994E+00 | -4.4621E+00 | 6.8427E+00 | -6.1422E+00 | 2.8439E+00 | -4.481E-01 |
| 5 | 99 | -1.4561E-01 | 1.1719E-01 | -2.5713E-01 | 1.2581E+00 | -3.3013E+00 | 5.5925E+00 | -5.8305E+00 | 3.3563E+00 | -8.1976E-01 |
| 6 | -99 | -1.0628E-01 | 1.7413E-01 | -4.8834E-01 | 1.5359E+00 | -2.892E+00 | 3.56E+00 | -2.756E+00 | 1.2084E+00 | -2.3179E-01 |
| 7 | -4.2644 | -1.4188E-01 | 2.5341E-02 | -4.6865E-02 | 6.6386E-02 | -5.0989E-02 | 2.4959E-02 | -7.5636E-03 | 1.2831E-03 | -9.3491E-05 |
| 8 | -3.8891 | -7.9348E-02 | 1.1092E-02 | -1.0635E-02 | 1.63E-02 | -1.2087E-02 | 4.9106E-03 | -1.1299E-03 | 1.3884E-04 | -7.1158E-06 |
| 9 | 2.2799 | -6.3294E-02 | 4.1487E-02 | -1.866E-02 | 5.4822E-03 | -1.226E-03 | 2.2756E-04 | -3.1242E-05 | 2.5706E-06 | -9.1493E-08 |
| 10 | -71.0811 | -4.2359E-02 | 5.2242E-03 | 1.6123E-03 | -7.6425E-04 | 1.5964E-04 | -2.9569E-05 | 4.7795E-06 | -4.4546E-07 | 1.6349E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.173 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.48 mm and the rays meet; with
  the printed ones it is 5.32 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 6.6 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The patent prints A12 of surface 4 without the minus sign. With it the rays meet over nearly the
  whole field, without it they do not, and the other examples have it negative.
