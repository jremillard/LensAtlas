# Miniature camera lens, 4 elements, 1.88 mm

- lens: US11971521B2/example-1
- source: US11971521B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: not given
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.88 mm, with a half field of 40.4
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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0778 | air | 0 in the patent, stop |
| 2 | 1.5715 | 0.2922 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.2365 | 0.0989 | air | 2 in the patent, asphere |
| 4 | 1.1294 | 0.4031 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0414 | 0.2789 | air | 4 in the patent, asphere |
| 6 | -1.7798 | 0.4669 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -11.7739 | 0.08 | air | 6 in the patent, asphere |
| 8 | 0.6075 | 0.3285 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.9712 | 0.3309 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.8482 | 2.3283E-01 | -1.1727E+00 | 7.4559E+00 | -5.0712E+01 | 2.2582E+02 | -6.051E+02 | 9.3986E+02 |
| 3 | -17.6665 | 4.5588E-01 | -4.3777E+00 | 1.445E+01 | -2.9451E+01 | 1.5319E+01 | 7.7591E+01 | -1.9035E+02 |
| 4 | -13.8654 | 9.3285E-01 | -5.8615E+00 | 2.8856E+01 | -1.2181E+02 | 3.495E+02 | -6.6323E+02 | 8.0784E+02 |
| 5 | -0.1462 | 2.397E-01 | -8.0595E-01 | 4.4129E+00 | -2.6405E+01 | 7.3432E+01 | -1.1105E+02 | 9.5883E+01 |
| 6 | -15.3806 | 1.9934E-02 | -1.2155E+00 | 8.1722E+00 | -2.9215E+01 | 5.7375E+01 | -6.2617E+01 | 3.7025E+01 |
| 7 | 7.3531 | -2.7853E+00 | 1.3881E+01 | -5.2274E+01 | 1.4078E+02 | -2.6036E+02 | 3.1874E+02 | -2.4382E+02 |
| 8 | -4.2905 | -3.497E-01 | 2.7239E+00 | -1.4771E+01 | 4.5362E+01 | -8.773E+01 | 1.0825E+02 | -8.2882E+01 |
| 9 | -1.3241 | 2.852E-01 | -2.7765E+00 | 7.3267E+00 | -1.1748E+01 | 1.202E+01 | -7.8191E+00 | 3.0937E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -7.8001E+02 | 2.6719E+02 |
| 3 | 1.7506E+02 | -5.9463E+01 |
| 4 | -5.7186E+02 | 1.7745E+02 |
| 5 | -4.4882E+01 | 8.9482E+00 |
| 6 | -1.0273E+01 | 7.8009E-01 |
| 7 | 1.0478E+02 | -1.9171E+01 |
| 8 | 3.5965E+01 | -6.7961E+00 |
| 9 | -6.6945E-01 | 5.9245E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.035 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -15.76 | mm | 0.126 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.35 | mm | 0.0188 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.905 mm and the patent prints 1.88. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
