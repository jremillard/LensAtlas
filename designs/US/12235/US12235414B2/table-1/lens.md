# Miniature camera lens, 5 elements, 7.48 mm

- lens: US12235414B2/table-1
- source: US12235414B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 7.48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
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
| 1 | 2.44 | 2.033 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -7.738 | 0.13 | air | asphere |
| 3 | 37.893 | 0.35 | 1.6701 / 19.39 | element 2, asphere |
| 4 | 3.333 | 1.133 | air | asphere |
| 5 | 1.957 | 0.25 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 1.394 | 1.084 | air | asphere |
| 7 | 22.014 | 0.577 | 1.6701 / 19.39 | element 4, asphere |
| 8 | -12.462 | 0.095 | air | asphere |
| 9 | -3.492 | 0.308 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -6.776 | 0.276 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.735 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44124 | 7.8712E-04 | 1.0659E-03 | -1.7764E-03 | 1.5113E-03 | -8.0355E-04 | 2.5787E-04 | -4.971E-05 |
| 2 | 9.9895 | -4.7059E-03 | 5.4933E-03 | 1.9582E-03 | -4.0313E-03 | 2.337E-03 | -7.4552E-04 | 1.4033E-04 |
| 3 | 67.961 | -2.8894E-02 | 7.1927E-03 | 1.9184E-02 | -2.2594E-02 | 1.3407E-02 | -4.8218E-03 | 1.0734E-03 |
| 4 | 1.9002 | -2.3899E-02 | 4.6936E-04 | 2.2251E-02 | -2.5625E-02 | 2.0919E-02 | -1.3728E-02 | 6.7943E-03 |
| 5 | -10.105 | 1.1305E-01 | -2.275E-01 | 2.8414E-01 | -3.608E-01 | 3.7094E-01 | -2.6905E-01 | 1.2421E-01 |
| 6 | -7.2248 | 2.6817E-01 | -4.6954E-01 | 6.8945E-01 | -8.7633E-01 | 8.5559E-01 | -5.7856E-01 | 2.4925E-01 |
| 7 | 34.717 | -2.3779E-02 | -5.7521E-02 | 1.319E-01 | -2.7114E-01 | 3.2413E-01 | -2.3193E-01 | 9.7439E-02 |
| 8 | 21.003 | -6.7146E-02 | 1.8537E-02 | -1.1793E-02 | -5.1151E-03 | 1.5412E-02 | -1.2517E-02 | 4.6689E-03 |
| 9 | -18.264 | -1.7052E-01 | 2.0399E-01 | -1.3194E-01 | 7.9266E-02 | -4.6645E-02 | 1.9717E-02 | -4.9869E-03 |
| 10 | -54.393 | -9.8849E-02 | 8.5278E-02 | -4.6551E-03 | -4.2331E-02 | 3.7502E-02 | -1.6956E-02 | 4.3984E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5.1747E-06 | -2.2382E-07 |
| 2 | -1.4638E-05 | 6.5627E-07 |
| 3 | -1.373E-04 | 7.8108E-06 |
| 4 | -2.0232E-03 | 2.6005E-04 |
| 5 | -3.2058E-02 | 3.3678E-03 |
| 6 | -6.0375E-02 | 6.0902E-03 |
| 7 | -2.1783E-02 | 1.9825E-03 |
| 8 | -7.5009E-04 | 3.5791E-05 |
| 9 | 6.714E-04 | -3.7256E-05 |
| 10 | -6.1448E-04 | 3.5645E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
