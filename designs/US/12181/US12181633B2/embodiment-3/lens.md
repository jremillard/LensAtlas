# Wide-angle lens, 4 elements, 1.56 mm

- lens: US12181633B2/embodiment-3
- source: US12181633B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: not given
- half_field_deg: 55.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.56 mm, with a half field
of 55.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.526 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 55.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.3474 | 0.3635 | 1.54 / 55.9 | element 1, asphere |
| 2 | 15.9618 | 0.5871 | air | asphere |
| 3 | -89.323 | 0.4904 | 1.55 / 56.1 | element 2, asphere |
| 4 | -2.0986 | 0.2774 | air | asphere |
| 5 | 3.466 | 0.67 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.9269 | 0.02 | air | asphere |
| 7 | 1.5788 | 0.3956 | 1.67 / 20.4 | element 4, asphere |
| 8 | 0.628 | 0.2603 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.4758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.1192E-01 | -5.3758E-01 | 1.0283E+00 | -1.5362E+00 | 1.6925E+00 | -1.2878E+00 | 6.3674E-01 |
| 2 | 0 | 7.8928E-01 | -2.9304E+00 | 1.7245E+01 | -6.6615E+01 | 1.5567E+02 | -2.08E+02 | 1.44E+02 |
| 3 | 0 | -5.137E-01 | 2.798E+00 | -7.4991E+01 | 7.4294E+02 | -3.7968E+03 | 7.4452E+03 | 0 |
| 4 | 7.2761 | -1.937E-01 | -5.7271E+00 | 7.329E+01 | -6.3524E+02 | 3.5179E+03 | -1.2566E+04 | 2.787E+04 |
| 5 | -13.7743 | 3.9905E-01 | -2.4635E+00 | 1.2078E+01 | -4.2185E+01 | 9.3083E+01 | -1.2504E+02 | 9.3921E+01 |
| 6 | -1 | 1.1624E+00 | -5.8005E+00 | 2.1902E+01 | -4.9868E+01 | 6.5754E+01 | -4.5221E+01 | 8.0043E+00 |
| 7 | 0 | -1.6978E-01 | -4.6862E+00 | 2.0467E+01 | -5.0846E+01 | 7.6778E+01 | -6.9281E+01 | 3.4097E+01 |
| 8 | -1.632 | -1.1833E+00 | 2.1614E+00 | -3.0419E+00 | 3.0042E+00 | -1.9902E+00 | 8.3823E-01 | -2.0493E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.5355E-01 | 0 |
| 2 | -3.9965E+01 | 0 |
| 3 | 0 | 0 |
| 4 | -3.4871E+04 | 1.8733E+04 |
| 5 | -3.2958E+01 | 3.0751E+00 |
| 6 | 7.3309E+00 | -3.128E+00 |
| 7 | -6.9909E+00 | 0 |
| 8 | 2.3778E-02 | -6.2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.54702). The indexes
  are printed with two decimals only. The spaces add up to the printed TTL of 3.75 mm.
