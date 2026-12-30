# Miniature camera lens, 4 elements, 1.95 mm

- lens: US11099355B2/table-1
- source: US11099355B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.95 mm.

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
- Field: image heights up to 2.47.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.3375 | 0.65 | 1.53 / 55.8 | element 1, asphere |
| 2 | 6.6251 | 1.2212 | air | asphere |
| 3 | infinity | 0.1525 | air | stop in the patent, stop |
| 4 | -17.5295 | 1.3747 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | -9.6204 | 0.3287 | air | 4 in the patent, asphere |
| 6 | 1.9273 | 2.5097 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.7849 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.4511 | 1.2218 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 1.8713 | 0.9759 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2446 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -17.9615 | 3.0642E-02 | -7.2951E-03 | 1.2109E-03 | -1.2987E-04 | 8.262E-06 | -2.7182E-07 | 3.1667E-09 |
| 2 | 6.3792 | 1.1256E-01 | -7.4553E-02 | 1.1962E-01 | -1.1722E-01 | 6.4425E-02 | -1.7817E-02 | 1.8859E-03 |
| 4 | -6.9733 | -9.6298E-02 | 3.2387E-01 | -1.1075E+00 | 2.0286E+00 | -2.1221E+00 | 1.1737E+00 | -2.6935E-01 |
| 5 | 26.9277 | -1.4363E-01 | 1.1071E-01 | -1.1036E-01 | 7.7104E-02 | -3.4727E-02 | 8.777E-03 | -9.6168E-04 |
| 6 | -6.612 | 8.599E-03 | -7.0148E-04 | -1.1257E-03 | 5.2453E-04 | -1.1488E-04 | 1.3396E-05 | -6.6236E-07 |
| 7 | -7.9763 | 8.6813E-03 | -3.2359E-03 | -2.5427E-03 | 1.2039E-03 | -2.2194E-04 | 2.0108E-05 | -7.5337E-07 |
| 8 | -1.1513 | -7.4705E-03 | -4.1334E-03 | -6.6334E-04 | -1.719E-05 | -3.676E-06 | 2.0842E-05 | -3.023E-06 |
| 9 | -4.4913 | -1.5401E-02 | 1.3561E-02 | -8.0973E-03 | 2.4632E-03 | -2.8327E-04 | 1.6408E-05 | -2.8404E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.93578). The
  patent means something else, or the number was misread.
- Misprint corrected: A10 of surface 1 is -1.2987E-04 here, the patent prints 1.2987E-04; A10 of
  surface 2 is -1.1722E-01 here, the patent prints 1.1722E-01. As printed, real rays do not come
  together; with the corrected values they do over most of the field, and the other embodiments have
  the same sign and size there.
