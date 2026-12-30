# Miniature camera lens, 6 elements, 4 mm, f/2.8

- lens: US9678310B2/example-4
- source: US9678310B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is 4
mm at f/2.8, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.152778 | 0.303593 | 1.51 / 56.8 | element 1, asphere |
| 3 | 10.159658 | 0.077275 | air | asphere |
| 4 | 6.219245 | 0.10433 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.353031 | 0.354965 | air | asphere |
| 6 | -8.266512 | 0.123829 | 1.63 / 23.8 | element 3, asphere |
| 7 | -9.8932 | 0.643763 | air | asphere |
| 8 | -7.130996 | 0.292307 | 1.54 / 55.9 | element 4, asphere |
| 9 | -2.086276 | 0.534767 | air | asphere |
| 10 | -1.378463 | 0.183911 | 1.54 / 55.9 | element 5, asphere |
| 11 | -0.920547 | 0.233322 | air | asphere |
| 12 | -1.368934 | 0.148256 | 1.54 / 55.9 | element 6, asphere |
| 13 | 2.390504 | 0.197715 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 |  |
| 15 | infinity | 0.483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.6867724 | 3.11766E-01 | -1.4930332E-01 | 1.7504183E-01 | -8.5732546E-02 | 1.6208774E-01 | -3.0035684E-01 |
| 3 | 106.0641 | -3.8781814E-02 | 2.0910481E-01 | -1.98541E-01 | -1.2898235E-01 | 1.2956948E-01 | -2.8085047E-01 |
| 4 | -175.15826 | 1.1785485E-01 | 1.1554505E-01 | 3.6431461E-01 | -1.177086E+00 | 1.04923E+00 | -6.1806181E-01 |
| 5 | 5.0856043 | 3.5888263E-02 | 1.8292402E-01 | 5.4039908E-02 | -3.4390106E-01 | 5.0461465E-01 | 4.1455242E-01 |
| 6 | -450.00559 | -4.2967593E-01 | -7.872439E-02 | 3.1271252E-01 | -4.3734148E-01 | 1.0916784E+00 | 9.5251613E-01 |
| 7 | 89.111829 | -3.0460387E-01 | -1.2351341E-01 | 2.5016114E-01 | 2.614905E-03 | 2.5484908E-01 | 5.3657077E-01 |
| 8 | 51.118472 | -9.6634327E-02 | -4.4717695E-02 | -2.4893022E-01 | 8.9553971E-02 | 1.2207775E-02 | -5.4313761E-03 |
| 9 | 1.9974438 | -3.3887166E-03 | 7.9466818E-03 | -1.874897E-01 | 6.5975151E-02 | 3.859408E-02 | 2.1027712E-03 |
| 10 | 0.086332365 | 7.9464707E-02 | -2.7323299E-04 | -5.7513127E-03 | 6.1913902E-03 | 5.6036573E-03 | -3.1744398E-03 |
| 11 | -5.4955726 | -1.0388535E-01 | 1.289578E-01 | -1.2652192E-01 | 6.6704873E-02 | -1.8282427E-02 | 1.7661958E-03 |
| 12 | -11.130744 | -1.0314252E-01 | -8.372621E-03 | 1.4326135E-02 | -1.0472867E-03 | -2.4046169E-04 | -6.503089E-06 |
| 13 | -58.582439 | -9.2038345E-02 | 1.556669E-02 | -4.8717366E-03 | 1.5445189E-03 | -3.6152741E-04 | 1.533088E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
