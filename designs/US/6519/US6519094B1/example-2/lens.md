# Zoom lens, 10 elements, 3.01 to 65.577 mm, f/1.722 to 2.923

- lens: US6519094B1/example-2
- source: US6519094B1
- example: Example 2, tables 4 to 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.01 to 65.577
- f_number: 1.722 to 2.923
- half_field_deg: 32.7745 to 1.5575
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.01 to 65.577
mm at f/1.722 to 2.923, with a half field of 32.7745 to 1.5575 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.01 | 2000 | 1.722 | 32.7745 | 0.7 | 21.74 | 8.31 | 2.01 | 4.768596 |
| 2 | 30.385 | 2000 | 2.745 | 3.351 | 17.33 | 5.11 | 2.616 | 7.704 | 4.775927 |
| 3 | 65.577 | 2000 | 2.923 | 1.5575 | 20.298 | 2.142 | 6.307 | 4.013 | 4.795747 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.72 | 0.75 | 1.80518 / 25.4 | element 1 |
| 2 | 19.74 | 4.98 | 1.58913 / 61.2 | element 2 |
| 3 | -602.11 | 0.15 | air |  |
| 4 | 19.52 | 2.83 | 1.60311 / 60.7 | element 3 |
| 5 | 55.4 | d5 | air |  |
| 6 | 55.4 | 0.62 | 1.805 / 39.6 | element 4 |
| 7 | 4.49 | 2.62 | air |  |
| 8 | -8.59 | 0.8 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.56 | 2 | 1.80518 / 25.5 | element 6 |
| 10 | 61.57 | d10 | air |  |
| 11 | 8.46 | 3.2 | 1.66546 / 55.4 | element 7, asphere |
| 12 | -16.89 | 0.15 | air | asphere |
| 13 | 99.8 | 0.6 | 1.80518 / 25.5 | element 8 |
| 14 | 10.29 | d14 | air |  |
| 15 | 14.88 | 2.6 | 1.60602 / 57.8 | element 9, asphere |
| 16 | -7.68 | 0.7 | 1.68893 / 31.2 | element 10 |
| 17 | -15.27 | d17 | air |  |
| 18 | infinity | 2.8 | 1.51633 / 64.1 | filters and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -5.45138 | -9.83644E-04 | -5.46488E-06 |
| 11 | 0.22679 | -2.80073E-04 | 3.58391E-06 |
| 12 | 2.53793 | 3.17578E-04 | 5.70393E-06 |
| 15 | -7.7652 | 1.50745E-04 | -2.00892E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 2, tables 4 to 6, in text.md |
| f_2 | focal length | position 2 | 30.385 | mm | 0.122 | printed | Example 2, tables 4 to 6, in text.md |
| f_3 | focal length | position 3 | 65.577 | mm | 0.262 | printed | Example 2, tables 4 to 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- **Misprint corrected:** the term E of surface 8 is printed as "-5.46488 x 10^6"; the power is -6
  as in the other rows.
- The table was read by an AI from the text of the patent and traced before it was taken.
