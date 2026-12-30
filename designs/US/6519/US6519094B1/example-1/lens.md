# Zoom lens, 10 elements, 3.01 to 66.285 mm, f/1.668 to 2.996

- lens: US6519094B1/example-1
- source: US6519094B1
- example: Example 1, tables 1 to 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.01 to 66.285
- f_number: 1.668 to 2.996
- half_field_deg: 32.37 to 1.559
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.01 to 66.285
mm at f/1.668 to 2.996, with a half field of 32.37 to 1.559 degrees. The table gives 3 positions.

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
| 1 | 3.01 | 2000 | 1.668 | 32.37 | 0.7 | 21.74 | 8.3148 | 2.005 | 3.61841 |
| 2 | 31.416 | 2000 | 2.425 | 3.2315 | 17.518 | 4.922 | 2.178 | 8.172 | 3.612848 |
| 3 | 66.285 | 2000 | 2.996 | 1.559 | 20.448 | 1.992 | 6.026 | 4.294 | 3.59491 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.11 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 20.45 | 5 | 1.58913 / 61.2 | element 2 |
| 3 | -195.14 | 0.15 | air |  |
| 4 | 18.87 | 2.8 | 1.60311 / 60.7 | element 3 |
| 5 | 51.4 | d5 | air |  |
| 6 | 51.4 | 0.6 | 1.805 / 39.6 | element 4 |
| 7 | 4.32 | 2.62 | air |  |
| 8 | -9.02 | 0.8 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.3 | 2.1 | 1.80518 / 25.5 | element 6 |
| 10 | 55.17 | d10 | air |  |
| 11 | 7.44 | 3.45 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -17.74 | 0.45 | air | asphere |
| 13 | 25.09 | 0.6 | 1.80518 / 25.5 | element 8 |
| 14 | 8.03 | d14 | air |  |
| 15 | 9.86 | 0.6 | 1.68893 / 31.2 | element 9 |
| 16 | 5.19 | 2.55 | 1.60602 / 57.8 | element 10 |
| 17 | -30.85 | d17 | air | asphere |
| 18 | infinity | 2.8 | 1.51633 / 64.1 | filters and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -5.6032 | -8.42949E-04 | -6.22297E-06 |
| 11 | 0.16411 | -3.65163E-04 | 8.68619E-07 |
| 12 | 2.79962 | 3.13877E-04 | 6.21387E-06 |
| 17 | -70.3821 | -1.39134E-04 | 4.91233E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 1, tables 1 to 3, in text.md |
| f_2 | focal length | position 2 | 31.416 | mm | 0.126 | printed | Example 1, tables 1 to 3, in text.md |
| f_3 | focal length | position 3 | 66.285 | mm | 0.265 | printed | Example 1, tables 1 to 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- Example 3 is left out: with its printed numbers the image moves by 0.4 mm over the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
