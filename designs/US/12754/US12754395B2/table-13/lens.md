# Camera lens, 6 elements, 11.8 mm, f/7.06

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
- f_number: 7.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 11.8 mm at f/7.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.455237 | -9.87262E-04 | -1.2827E-04 | -2.4E-05 | -6E-06 | 2.9038E-07 | 7.06262E-08 |
| 2 | -11.2829 | -8.83469E-04 | -1.19835E-04 | -3.1E-05 | -1E-05 | 2E-06 | 2.93841E-07 |
| 3 | -1.4644 | 6.46611E-08 | 2.7E-05 | -6E-06 | -1E-06 | -1E-06 | 8.66004E-09 |
| 4 | 3.11879 | 1.90692E-07 | -6.1E-05 | -2.7E-05 | 4E-06 | -6E-06 | -2E-06 |
| 5 | -99 | 6.71784E-08 | 2.4E-05 | 4.3E-05 | 2E-06 | -3E-06 | -1E-06 |
| 6 | -0.556441 | 6.57249E-09 | -2.21995E-04 | 5.4E-05 | 1.8E-05 | 2E-06 | 2.69619E-07 |
| 7 | -0.088443 | 4.0351E-04 | 1.12159E-04 | 5.1E-05 | 1.6E-05 | 2E-06 | 1E-06 |
| 8 | 0.26522 | -1.84176E-04 | 2.06342E-04 | 5.1E-05 | 3E-06 | -4E-06 | 4.40597E-07 |
| 9 | -7.08972 | 4.0891E-07 | -2.54833E-04 | -2.6798E-04 | 7E-06 | 4E-06 | 3E-06 |
| 10 | -5.11014 | 2.09745E-07 | -1.47462E-03 | -2.22545E-04 | 6E-05 | -7E-06 | -2.45934E-07 |
| 11 | 3.25616 | 2E-06 | -2.22507E-03 | 6.60662E-04 | 1.51582E-04 | -7E-06 | -4E-06 |
| 12 | 15.4771 | 1.52511E-07 | 3.71137E-03 | -2.24257E-04 | -1.90633E-05 | 1.91388E-05 | -2.75613E-06 |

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
