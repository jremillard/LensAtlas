# Miniature camera lens, 4 elements, 1.33 mm

- lens: US11199699B2/table-4
- source: US11199699B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.6169 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.5137 | 2.732 | air | asphere |
| 3 | -9.4857 | 0.8017 | 1.62 / 23.5 | element 2, asphere |
| 4 | -18.9104 | 0.4691 | air | asphere |
| 5 | infinity | 0.4676 | air | stop in the patent, stop |
| 6 | 13.3716 | 1.5329 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.3495 | 0.71 | air | 6 in the patent, asphere |
| 8 | 8.021 | 1.687 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -5.0401 | 1.7092 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.6804 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.6816 | 3.2513E-03 | -4.5464E-04 | 4.2215E-05 | -2.4388E-06 | 8.5923E-08 | -1.6933E-09 | 1.4186E-11 |
| 2 | -1.8432 | 4.9848E-02 | -1.3412E-02 | 1.011E-02 | -5.0566E-03 | 1.4037E-03 | -1.9848E-04 | 1.0821E-05 |
| 3 | 0 | -1.4665E-02 | 9.9528E-03 | -4.6862E-03 | 2.5192E-03 | -8.7415E-04 | 1.4724E-04 | -9.1191E-06 |
| 4 | 0 | 6.2869E-03 | 2.76E-02 | -3.7309E-02 | 4.0859E-02 | -2.0944E-02 | 4.4792E-03 | -7.9166E-05 |
| 6 | -8.4774 | -9.0817E-03 | 2.7329E-03 | 1.0834E-04 | -8.768E-04 | 4.4106E-04 | -8.554E-05 | 5.5642E-06 |
| 7 | -0.3875 | 2.8477E-03 | -1.5243E-03 | -1.419E-03 | 1.5157E-03 | -6.4996E-04 | 1.2563E-04 | -9.131E-06 |
| 8 | 1.109 | 7.474E-03 | -3.104E-04 | 4.1243E-05 | 7.9709E-05 | -3.6761E-05 | 5.9184E-06 | -3.6407E-07 |
| 9 | 0 | 1.7515E-02 | -1.3089E-03 | 1.2461E-03 | -4.1902E-04 | 9.5175E-05 | -1.3557E-05 | 7.5094E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.33803). The
  patent means something else, or the number was misread.
