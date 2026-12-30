# Miniature camera lens, 5 elements, 3.46 mm

- lens: US11402611B2/table-25
- source: US11402611B2
- example: Table 25, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: not given
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
and camera device including five lenses of ++-+-, ++--- or ++--+ refractive powers". It has 5
elements and 10 aspheric surfaces. The focal length is 3.46 mm, with a half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2233 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4394 | 0.3713 | 1.54 / 56.1 | element 1, asphere |
| 2 | 1.8621 | 0.2607 | air | asphere |
| 3 | 2.3402 | 0.5548 | 1.54 / 56.1 | element 2, asphere |
| 4 | -11.5934 | 0.0301 | air | asphere |
| 5 | 4.0494 | 0.2201 | 1.66 / 20.4 | element 3, asphere |
| 6 | 2.3104 | 0.5332 | air | asphere |
| 7 | -6.7193 | 0.7136 | 1.64 / 23.5 | element 4, asphere |
| 8 | -5.9244 | 0.03 | air | asphere |
| 9 | 1.3168 | 0.4565 | 1.54 / 56.1 | element 5, asphere |
| 10 | 1.0005 | 0.4928 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.4069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.141 | 2.5612E-01 | -3.5916E-01 | 4.385E-01 | -5.3613E-01 | 4.9658E-01 | -3.6935E-01 | 1.3966E-01 |
| 2 | -8.3499 | 8.4419E-02 | -1.3685E-01 | -2.9156E-01 | 1.0233E+00 | -1.7578E+00 | 1.4816E+00 | -4.4974E-01 |
| 3 | -16.2309 | 8.6596E-02 | -2.2438E-01 | -4.2235E-02 | 6.1738E-01 | -1.6399E+00 | 1.9093E+00 | -7.4564E-01 |
| 4 | -87.6338 | -1.4457E-01 | -7.8704E-03 | 2.9381E-01 | -9.0874E-01 | 1.171E+00 | -6.2341E-01 | 1.0094E-01 |
| 5 | 10.6492 | -1.0725E-01 | 1.5467E-02 | 1.3955E-01 | -6.1606E-02 | -4.0483E-01 | 6.4526E-01 | -3.2315E-01 |
| 6 | -11.4374 | 1.4605E-01 | -2.6731E-01 | 6.5864E-01 | -1.0551E+00 | 1.0787E+00 | -6.4786E-01 | 1.6378E-01 |
| 7 | 13.3405 | 1.321E-01 | -2.5294E-01 | -1.0675E-01 | 1.3802E+00 | -3.5151E+00 | 4.6635E+00 | -3.4796E+00 |
| 8 | -99 | -1.5475E-01 | 3.9676E-01 | -6.0362E-01 | 5.3038E-01 | -2.9308E-01 | 1.0186E-01 | -2.127E-02 |
| 9 | -4.8871 | -3.5559E-01 | 3.5938E-01 | -3.1576E-01 | 1.8717E-01 | -6.8207E-02 | 1.5271E-02 | -2.0618E-03 |
| 10 | -2.1625 | -3.3079E-01 | 2.8664E-01 | -1.9011E-01 | 8.849E-02 | -2.8338E-02 | 6.055E-03 | -8.1338E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.3533E+00 | -2.1069E-01 |
| 8 | 2.3894E-03 | -1.0822E-04 |
| 9 | 1.5466E-04 | -4.9648E-06 |
| 10 | 6.1526E-05 | -1.9877E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | lens table of Table 25 in text.md |
| f_element1 | focal length of element 1 in air |  | 8.9 | mm | 0.0712 | printed | lens table of Table 25 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.63 | mm | 0.029 | printed | lens table of Table 25 in text.md |
| f_element3 | focal length of element 3 in air |  | -8.57 | mm | 0.0686 | printed | lens table of Table 25 in text.md |
| f_element4 | focal length of element 4 in air |  | 57.98 | mm | 0.464 | printed | lens table of Table 25 in text.md |
| f_element5 | focal length of element 5 in air |  | -15.58 | mm | 0.125 | printed | lens table of Table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.48269),
  `f_element1` (calculated 8.97733). The patent means something else, or the number was misread.
