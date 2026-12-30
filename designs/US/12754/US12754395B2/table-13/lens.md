# Camera lens, 6 elements, 11.8 mm

- lens: US12754395B2/table-13
- source: US12754395B2
- example: Table 13, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 11.8 mm.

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
| 1 | 4.3728 | 0.8516 | 1.537 / 55.7 | element 1, asphere |
| 2 | 11.9749 | 1.0766 | air | asphere |
| 3 | 11.2614 | 0.7576 | 1.537 / 55.7 | element 2, asphere |
| 4 | 10.7421 | 0.5483 | air | asphere |
| 5 | 30.077 | 0.896 | 1.537 / 55.7 | element 3, asphere |
| 6 | -3.218 | 0.1 | air | asphere |
| 7 | -3.009 | 0.8653 | 1.679 / 19.2 | element 4, asphere |
| 8 | -5.1152 | 0.4741 | air | asphere |
| 9 | -3.8904 | 1 | 1.668 / 20.4 | element 5, asphere |
| 10 | -3.3166 | 0.8466 | air | asphere |
| 11 | -4.3576 | 0.8 | 1.537 / 55.7 | element 6, asphere |
| 12 | 9.3111 | 1.8991 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 2.1648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.455237 | -9.87262E-04 | -1.2827E-04 | -2.4E-05 | -6E-06 | 2.9038E-07 | 7.06262E-08 | 1.04953E-08 |
| 2 | -11.2829 | -8.83469E-04 | -1.19835E-04 | -3.1E-05 | -1E-05 | 2E-06 | 2.93841E-07 | 2.40976E-09 |
| 3 | -1.4644 | -2.20182E-04 | 2.7E-05 | -6E-06 | -1E-06 | -1E-06 | 8.66004E-09 | -4.52979E-09 |
| 4 | 3.11879 | -1.04519E-04 | -6.1E-05 | -2.7E-05 | 4E-06 | -6E-06 | -2E-06 | -1.57859E-08 |
| 5 | -99 | -1.0386E-03 | 2.4E-05 | 4.3E-05 | 2E-06 | -3E-06 | -1E-06 | 1.97422E-07 |
| 6 | -0.556441 | 2.15577E-04 | -2.21995E-04 | 5.4E-05 | 1.8E-05 | 2E-06 | 2.69619E-07 | -2.13165E-07 |
| 7 | -0.088443 | 4.0351E-04 | 1.12159E-04 | 5.1E-05 | 1.6E-05 | 2E-06 | 1E-06 | 1.59132E-07 |
| 8 | 0.26522 | -1.84176E-04 | 2.06342E-04 | 5.1E-05 | 3E-06 | -4E-06 | 4.40597E-07 | 2.16543E-07 |
| 9 | -7.08972 | 4.39126E-03 | -2.54833E-04 | -2.6798E-04 | 7E-06 | 4E-06 | 3E-06 | -2E-06 |
| 10 | -5.11014 | 2.23334E-03 | -1.47462E-03 | -2.22545E-04 | 6E-05 | -7E-06 | -2.45934E-07 | -1.65031E-07 |
| 11 | 3.25616 | -1.77715E-02 | -2.22507E-03 | 6.60662E-04 | 1.51582E-04 | -7E-06 | -4E-06 | -5E-06 |
| 12 | 15.4771 | -3.16935E-02 | 3.71137E-03 | -2.24257E-04 | -1.90633E-05 | 1.91388E-05 | -2.75613E-06 | -8.52058E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.32599E-11 | 0 |
| 3 | -3.18003E-08 | 6.46611E-08 |
| 4 | 1.80364E-07 | 1.90692E-07 |
| 5 | 8.11374E-08 | 6.71784E-08 |
| 6 | -1.85956E-08 | 6.57249E-09 |
| 9 | -1E-06 | 4.0891E-07 |
| 10 | -7.30703E-08 | 2.09745E-07 |
| 11 | 1E-06 | 2E-06 |
| 12 | -9.31438E-08 | 1.52511E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.8 | mm | 0.051 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
