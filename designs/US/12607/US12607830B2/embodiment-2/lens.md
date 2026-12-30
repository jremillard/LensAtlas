# Camera lens, 7 elements, 3.03 mm

- lens: US12607830B2/embodiment-2
- source: US12607830B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 10 aspheric surfaces. The focal length is 3.03 mm.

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
| 1 | 2.702 | 1 | 1.804 / 46.57 | element 1 |
| 2 | 1.319 | 0.929 | air |  |
| 3 | 584.551 | 0.268 | 1.661 / 20.53 | element 2, asphere |
| 4 | -9.262 | 0.238 | air | asphere |
| 5 | 3.094 | 0.273 | 1.537 / 55.98 | element 3, asphere |
| 6 | 197.78 | 0.17 | air | asphere |
| 7 | 5.863 | 0.153 | 1.661 / 20.53 | element 4, asphere |
| 8 | 2.687 | 0.12 | air | asphere |
| 9 | 3.761 | 0.763 | 1.5891 / 61.25 | element 5 |
| 10 | -2.19 | 1.131 | air |  |
| 11 | 5.2 | 0.309 | 1.661 / 20.53 | element 6, asphere |
| 12 | 2.299 | 0.414 | air | asphere |
| 13 | 2.136 | 0.858 | 1.537 / 55.98 | element 7, asphere |
| 14 | 1.867 | 0.314 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.11576 | 0.096925 | -0.10929 | 0.26691 | -0.13791 | 0.068892 | 0.33302 | 0.064784 |
| 4 | -195.17 | 0.11681 | -0.010995 | 0.028618 | 0.10171 | -0.19268 | 0.32194 | 0.032751 |
| 5 | 6.9569 | 0.038012 | -0.043851 | 0.019059 | -0.010465 | -3.9336E-05 | 0.012667 | -9.9444E-04 |
| 6 | 5.4878E+04 | 0.0059753 | -0.038509 | -0.0085156 | 0.034369 | -0.02525 | -0.0044001 | 0.03229 |
| 7 | 15.545 | -0.096562 | -0.042799 | 0.059164 | -0.031872 | -0.012197 | 0.026373 | 0.0047272 |
| 8 | -7.6365 | -0.052513 | -0.017349 | 0.063207 | 0.063964 | -0.1889 | 0.13438 | 0.067545 |
| 11 | -14.06 | -0.88989 | 1.9702 | -4.5522 | 4.3933 | 1.7566 | -7.3623 | -1.6762 |
| 12 | -30.898 | -1.018 | 1.8341 | -3.7882 | 1.6879 | 6.2301 | -12.931 | 8.8437 |
| 13 | -16.611 | -3.3947 | -2.2963 | 30.304 | -80.507 | 40.146 | 62.615 | -32.542 |
| 14 | -6.9144 | -4.1886 | 8.2055 | -6.272 | -8.6872 | 10.979 | 6.7475 | -12.286 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 3 | -0.26452 | -0.11676 | 0 |
| 4 | -0.3319 | 0.25161 | 0.058574 |
| 5 | -0.0075031 | 0.0076261 | 0.0015693 |
| 6 | 0.0013568 | -0.0037113 | 0.0035423 |
| 7 | -0.015539 | 0.0074408 | -0.0013103 |
| 8 | -0.18561 | 0.11894 | -0.024595 |
| 11 | 16.732 | -15.854 | 4.4769 |
| 12 | 2.3701 | -6.4717 | 2.6215 |
| 13 | 0.094186 | 134.78 | -393.8 |
| 14 | 6.8693 | -8.5292 | 4.6949 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
