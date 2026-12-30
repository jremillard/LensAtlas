# Miniature camera lens, 5 elements, 1.653 mm

- lens: US11487083B2/embodiment-1
- source: US11487083B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.653
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 1.653 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.624 | 0.303 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 11.061 | 0.664 | air | asphere |
| 3 | 3.137 | 0.695 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -1.137 | 0.151 | air | asphere |
| 5 | -25.346 | 0.21 | 1.661 / 20.53 | element 3, asphere |
| 6 | 2.759 | 0.298 | air | asphere |
| 7 | -6.304 | 0.753 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -0.879 | 0.06 | air | asphere |
| 9 | 0.976 | 0.344 | 1.661 / 20.53 | element 5, asphere |
| 10 | 0.546 | 0.499 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.1323 | 6.7252E-01 | -1.2128E+00 | 2.2948E+00 | -3.4838E+00 | 3.9445E+00 | -3.1321E+00 | 1.6297E+00 |
| 2 | -89.094 | 8.8121E-01 | 6.2099E-01 | -1.9746E+01 | 1.6268E+02 | -7.5062E+02 | 2.1396E+03 | -3.7027E+03 |
| 3 | -70.412 | 1.9551E-01 | -1.4851E+00 | 2.7901E+01 | -5.8628E+02 | 6.583E+03 | -4.2022E+04 | 1.5268E+05 |
| 4 | -0.46101 | -2.1987E-01 | -3.2834E+00 | 4.5211E+01 | -3.5686E+02 | 1.7493E+03 | -5.4013E+03 | 1.013E+04 |
| 5 | -50.631 | -6.9011E-01 | -2.2966E+00 | 1.7893E+01 | -6.0801E+01 | 1.171E+02 | -1.1029E+02 | 3.1368E+00 |
| 6 | -47.466 | -9.5994E-03 | -2.9725E+00 | 1.575E+01 | -4.9198E+01 | 1.0054E+02 | -1.3352E+02 | 1.1079E+02 |
| 7 | -51.77 | 5.668E-01 | -2.1261E+00 | 6.4317E+00 | -1.3821E+01 | 1.9829E+01 | -1.8541E+01 | 1.0792E+01 |
| 8 | -2.032 | 2.8143E-01 | -9.769E-01 | 2.1904E+00 | -2.3879E+00 | 1.0265E+00 | 3.311E-01 | -5.8602E-01 |
| 9 | -3.8839 | -1.6867E-01 | -9.1041E-01 | 2.9421E+00 | -4.787E+00 | 4.787E+00 | -3.0402E+00 | 1.1824E+00 |
| 10 | -2.4703 | -5.0255E-01 | 6.4942E-01 | -6.0561E-01 | 3.9057E-01 | -1.7223E-01 | 5.0239E-02 | -9.2039E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.9493E-01 | 6.5406E-02 |
| 2 | 3.5731E+03 | -1.4734E+03 |
| 3 | -2.9543E+05 | 2.3726E+05 |
| 4 | -1.0534E+04 | 4.6426E+03 |
| 5 | 7.1799E+01 | -3.5251E+01 |
| 6 | -5.2057E+01 | 1.0508E+01 |
| 7 | -3.534E+00 | 4.9655E-01 |
| 8 | 2.5463E-01 | -3.8983E-02 |
| 9 | -2.5423E-01 | 2.301E-02 |
| 10 | 9.5326E-04 | -4.209E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.653 | mm | 0.00661 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
