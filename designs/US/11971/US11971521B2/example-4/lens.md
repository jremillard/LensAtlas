# Miniature camera lens, 4 elements, 1.79 mm

- lens: US11971521B2/example-4
- source: US11971521B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.79
- f_number: not given
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.79 mm, with a half field of 41.5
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
| 1 | infinity | 0.0553 | air | 0 in the patent, stop |
| 2 | 1.71 | 0.335 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.53 | 0.1693 | air | 2 in the patent, asphere |
| 4 | -5.6 | 0.4779 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -0.7676 | 0.03 | air | 4 in the patent, asphere |
| 6 | -9.9995 | 0.607 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.4401 | 0.2823 | air | 6 in the patent, asphere |
| 8 | 1.3024 | 0.33 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.6999 | 0.4249 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2329 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.901 | 1.6515E-01 | -2.8107E+00 | 2.439E+01 | -1.5718E+02 | 6.0625E+02 | -1.4038E+03 | 1.9013E+03 |
| 3 | -82.2118 | 1.2627E+00 | -1.4353E+01 | 7.9736E+01 | -2.9989E+02 | 7.2373E+02 | -1.0997E+03 | 1.0176E+03 |
| 4 | -37.2199 | -6.5812E-01 | -5.3763E-01 | 9.4286E+00 | -3.6454E+01 | 7.9305E+01 | -1.0026E+02 | 7.244E+01 |
| 5 | -4.2255 | -7.7158E-02 | -8.6768E-02 | -2.3077E+00 | 1.728E+01 | -4.3872E+01 | 5.6516E+01 | -4.0207E+01 |
| 6 | -93.9814 | 1.0596E+00 | -2.134E+00 | 4.2989E+00 | -7.1771E+00 | 8.7584E+00 | -7.3578E+00 | 4.0315E+00 |
| 7 | -4.4313 | -1.7835E-01 | -4.3507E-01 | 5.1302E+00 | -1.7392E+01 | 3.4367E+01 | -4.1753E+01 | 3.0527E+01 |
| 8 | -1.9079 | 2.0745E-01 | 1.2863E-01 | -3.9316E+00 | 1.5041E+01 | -3.1115E+01 | 3.7692E+01 | -2.6559E+01 |
| 9 | -10.4363 | 7.4256E-01 | -1.5947E+00 | 3.3004E+00 | -6.3527E+00 | 8.04E+00 | -6.1614E+00 | 2.7582E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.388E+03 | 4.234E+02 |
| 3 | -5.2242E+02 | 1.1385E+02 |
| 4 | -2.773E+01 | 4.3608E+00 |
| 5 | 1.5088E+01 | -2.3334E+00 |
| 6 | -1.3011E+00 | 1.8717E-01 |
| 7 | -1.2352E+01 | 2.1292E+00 |
| 8 | 1.0046E+01 | -1.5718E+00 |
| 9 | -6.6056E-01 | 6.488E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.79 | mm | 0.04 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -77.06 | mm | 0.616 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.35 | mm | 0.0108 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.35 | mm | 0.0188 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.64 | mm | 0.0291 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.82 mm and the patent prints 1.79. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
