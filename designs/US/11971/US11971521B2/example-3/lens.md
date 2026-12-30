# Miniature camera lens, 4 elements, 1.8 mm

- lens: US11971521B2/example-3
- source: US11971521B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: not given
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.8 mm, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0274 | air | 0 in the patent, stop |
| 2 | 1.71 | 0.3298 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.53 | 0.1695 | air | 2 in the patent, asphere |
| 4 | -5.6 | 0.4813 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -0.833 | 0.03 | air | 4 in the patent, asphere |
| 6 | 16.6086 | 0.5956 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.3629 | 0.3042 | air | 6 in the patent, asphere |
| 8 | 1.2771 | 0.33 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.49 | 0.4182 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2265 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.9554 | 2.1907E-01 | -3.2173E+00 | 2.5939E+01 | -1.608E+02 | 6.136E+02 | -1.4258E+03 | 1.9573E+03 |
| 3 | -82.8705 | 1.3184E+00 | -1.4621E+01 | 8.0873E+01 | -2.9977E+02 | 7.1641E+02 | -1.0862E+03 | 1.0102E+03 |
| 4 | -99 | -6.4539E-01 | 2.315E-01 | 5.3091E+00 | -2.3339E+01 | 5.201E+01 | -6.4903E+01 | 4.5161E+01 |
| 5 | -4.3224 | -7.8E-02 | -4.3786E-02 | -1.3352E+00 | 1.097E+01 | -2.8672E+01 | 3.7574E+01 | -2.7131E+01 |
| 6 | -99 | 8.5573E-01 | -1.5418E+00 | 2.7713E+00 | -4.1868E+00 | 4.7602E+00 | -3.8805E+00 | 2.1664E+00 |
| 7 | -4.3848 | -2.2313E-01 | 9.9351E-02 | 2.8969E+00 | -1.1798E+01 | 2.5579E+01 | -3.3244E+01 | 2.5687E+01 |
| 8 | -2.263 | 1.0339E-01 | 7.062E-01 | -6.1577E+00 | 2.0661E+01 | -4.0226E+01 | 4.7161E+01 | -3.2653E+01 |
| 9 | -2.5872 | 6.3495E-01 | -1.5747E+00 | 3.3558E+00 | -6.1184E+00 | 7.3142E+00 | -5.3268E+00 | 2.2607E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.457E+03 | 4.5394E+02 |
| 3 | -5.2511E+02 | 1.1664E+02 |
| 4 | -1.6224E+01 | 2.3126E+00 |
| 5 | 1.0326E+01 | -1.6172E+00 |
| 6 | -7.4721E-01 | 1.1851E-01 |
| 7 | -1.0917E+01 | 1.969E+00 |
| 8 | 1.2245E+01 | -1.91E+00 |
| 9 | -5.0659E-01 | 4.5243E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.033 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -74.97 | mm | 0.6 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.49 | mm | 0.0119 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.86 | mm | 0.0229 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.74 | mm | 0.0299 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.824 mm and the patent prints 1.8. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
