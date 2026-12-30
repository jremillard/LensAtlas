# Miniature camera lens, 5 elements, 3.69 mm

- lens: US11402611B2/table-34
- source: US11402611B2
- example: Table 34, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: not given
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
and camera device including five lenses of ++-+-, ++--- or ++--+ refractive powers". It has 5
elements and 10 aspheric surfaces. The focal length is 3.69 mm, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2166 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6324 | 0.4445 | 1.54 / 56.1 | element 1, asphere |
| 2 | 2.1214 | 0.2804 | air | asphere |
| 3 | 2.4447 | 0.649 | 1.54 / 56.1 | element 2, asphere |
| 4 | -8.9697 | 0.03 | air | asphere |
| 5 | 4.8581 | 0.2675 | 1.66 / 20.4 | element 3, asphere |
| 6 | 2.389 | 0.5877 | air | asphere |
| 7 | -24.7135 | 0.7409 | 1.64 / 23.5 | element 4, asphere |
| 8 | infinity | 0.03 | air | asphere |
| 9 | 1.3012 | 0.4565 | 1.54 / 56.1 | element 5, asphere |
| 10 | 1.0885 | 0.4884 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.4025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.8932 | 2.1093E-01 | -3.0439E-01 | 3.2918E-01 | -3.1678E-01 | 2.0401E-01 | -9.9588E-02 | 2.888E-02 |
| 2 | -12.3312 | 8.2839E-02 | -2.4443E-01 | 2.1314E-01 | -2.3789E-01 | 1.8178E-01 | -5.4025E-02 | 5.3547E-03 |
| 3 | -13.4936 | 6.1933E-02 | -1.8383E-01 | 1.961E-01 | -3.5505E-01 | 3.4044E-01 | -5.6513E-02 | -3.2198E-02 |
| 4 | -87.6338 | -3.5969E-02 | -1.9573E-01 | 4.908E-01 | -8.8766E-01 | 1.0049E+00 | -5.721E-01 | 1.241E-01 |
| 5 | 16.2009 | -4.9678E-02 | -3.5334E-02 | 9.8907E-03 | 2.0164E-01 | -4.2264E-01 | 3.6455E-01 | -1.3268E-01 |
| 6 | -13.2263 | 1.1097E-01 | -1.2268E-01 | 2.1733E-01 | -2.8842E-01 | 2.743E-01 | -1.6395E-01 | 4.0616E-02 |
| 7 | 13.3405 | 8.7998E-02 | -1.9587E-01 | 4.6556E-02 | 4.0447E-01 | -1.0028E+00 | 1.1603E+00 | -7.4096E-01 |
| 8 | -99 | -1.2844E-01 | 2.9529E-01 | -4.6552E-01 | 4.3881E-01 | -2.667E-01 | 1.0464E-01 | -2.5543E-02 |
| 9 | -6.3124 | -2.4041E-01 | 1.5186E-01 | -1.3115E-01 | 9.1713E-02 | -3.7603E-02 | 9.0739E-03 | -1.288E-03 |
| 10 | -1.9965 | -2.82E-01 | 1.9086E-01 | -1.0195E-01 | 3.9366E-02 | -1.0573E-02 | 1.9464E-03 | -2.3446E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 2.4572E-01 | -3.2579E-02 |
| 8 | 3.5186E-03 | -2.0838E-04 |
| 9 | 1.0014E-04 | -3.304E-06 |
| 10 | 1.6513E-05 | -5.1069E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | lens table of Table 34 in text.md |
| f_element1 | focal length of element 1 in air |  | 9.86 | mm | 0.0789 | printed | lens table of Table 34 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.6 | mm | 0.051 | printed | lens table of Table 34 in text.md |
| f_element3 | focal length of element 3 in air |  | -7.43 | mm | 0.0594 | printed | lens table of Table 34 in text.md |
| f_element4 | focal length of element 4 in air |  | -38.63 | mm | 0.309 | printed | lens table of Table 34 in text.md |
| f_element5 | focal length of element 5 in air |  | -50.16 | mm | 0.401 | printed | lens table of Table 34 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.72223),
  `f_element1` (calculated 9.9446). The patent means something else, or the number was misread.
