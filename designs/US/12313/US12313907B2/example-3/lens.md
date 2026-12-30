# Miniature camera lens, 5 elements, 5.84 mm, f/2.41

- lens: US12313907B2/example-3
- source: US12313907B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.84
- f_number: 2.41
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 12 aspheric surfaces. The focal length is 5.84 mm at f/2.41.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5907 | air |  |
| 2 | 1.5346 | 0.8559 | 1.544 / 55.86 | element 1, asphere |
| 3 | 8.7385 | 0.1171 | air | asphere |
| 4 | 6.167 | 0.24 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.4017 | 0.2659 | air | asphere |
| 6 | 3.9394 | 0.27 | 1.535 / 55.66 | element 3, asphere |
| 7 | 4.5849 | 0.5854 | air | asphere |
| 8 | infinity | 0.24 | 1.661 / 20.37 | asphere |
| 9 | infinity | 0.7564 | air | asphere |
| 10 | 87.9816 | 0.3371 | 1.544 / 55.86 | element 4, asphere |
| 11 | 4.0169 | 0.2344 | air | asphere |
| 12 | -13.8533 | 0.6678 | 1.661 / 20.37 | element 5, asphere |
| 13 | -22.0494 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.360111E-03 | -2.532439E-03 | 1.222467E-02 | -1.148918E-02 | 4.53764E-03 | 0 | 0 |
| 3 | 0 | -1.029233E-01 | 2.875278E-01 | -2.9918E-01 | 1.685134E-01 | -4.288997E-02 | 0 | 0 |
| 4 | 0 | -2.987961E-01 | 8.565776E-01 | -1.175185E+00 | 1.004998E+00 | -5.171166E-01 | 1.23564E-01 | -6.74431E-03 |
| 5 | 0 | -3.107843E-01 | 9.017832E-01 | -1.250859E+00 | 1.206544E+00 | -4.851842E-01 | -1.754416E-01 | 1.599663E-01 |
| 6 | 0 | -2.008954E-01 | 2.524251E-01 | 3.445972E-01 | -8.881592E-01 | 9.593519E-01 | -5.3231E-01 | 1.170526E-01 |
| 7 | 0 | -1.064039E-01 | 1.039374E-01 | 4.197412E-01 | -8.35553E-01 | 7.286866E-01 | -2.322618E-01 | 0 |
| 8 | 0 | -1.848255E-01 | 1.35047E-01 | -2.452407E-01 | 4.689614E-01 | -5.140055E-01 | 2.794031E-01 | -6.597909E-02 |
| 9 | 0 | -1.659011E-01 | 1.716819E-01 | -2.667411E-01 | 3.866201E-01 | -3.112977E-01 | 1.232119E-01 | -1.911433E-02 |
| 10 | 0 | -1.108742E-01 | -8.7586E-02 | 1.169655E-01 | -5.369765E-02 | 1.318656E-03 | -1.724975E-03 | 9.439471E-05 |
| 11 | 0 | -8.063112E-02 | -8.392601E-03 | 1.541004E-02 | -1.127344E-02 | 4.881495E-03 | -1.020647E-03 | 7.961936E-05 |
| 12 | 0 | -8.533413E-02 | 1.377568E-01 | -1.202921E-01 | 5.250354E-02 | -1.20799E-02 | 1.42045E-03 | -6.779891E-05 |
| 13 | 0 | -1.109971E-01 | 7.592637E-02 | -3.698047E-02 | 1.074372E-02 | -1.819327E-03 | 1.721253E-04 | -7.169827E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.84 | mm | 0.0234 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
