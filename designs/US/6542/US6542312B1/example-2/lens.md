# Zoom lens, 10 elements, 3.731 to 51.618 mm, f/1.873 to 3.078

- lens: US6542312B1/example-2
- source: US6542312B1
- example: Example 2, tables 10 to 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.731 to 51.618
- f_number: 1.873 to 3.078
- half_field_deg: 29.888 to 2.246
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
using the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.731 to 51.618 mm
at f/1.873 to 3.078, with a half field of 29.888 to 2.246 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.731 | 2000 | 1.873 | 29.888 | 0.6 | 15.352 | 7.813 | 1.01 | 1.646697 |
| 2 | 23.542 | 2000 | 2.296 | 4.821 | 11.578 | 4.374 | 2.252 | 6.571 | 1.646548 |
| 3 | 51.618 | 2000 | 3.078 | 2.246 | 14.101 | 1.851 | 6.088 | 2.735 | 1.647064 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.25 | 0.7 | 1.80518 / 25.5 | element 1 |
| 2 | 16.15 | 4.1 | 1.60311 / 60.7 | element 2 |
| 3 | -121.024 | 0.15 | air |  |
| 4 | 14.261 | 2.35 | 1.60311 / 60.7 | element 3 |
| 5 | 42.353 | d5 | air |  |
| 6 | 42.353 | 0.5 | 1.806 / 40.7 | element 4 |
| 7 | 4.089 | 1.97 | air |  |
| 8 | -6.325 | 0.6 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 4.388 | 1.9 | 1.80518 / 25.5 | element 6 |
| 10 | -274.744 | d10 | air |  |
| 11 | 6.51 | 3.55 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -10.819 | 0.57 | air | asphere |
| 13 | 11.074 | 1.4 | 1.51633 / 64.1 | element 8 |
| 14 | -350 | 0.5 | 1.84666 / 23.9 | element 9 |
| 15 | 5.629 | d15 | air |  |
| 16 | 7.425 | 2.05 | 1.5145 / 63.1 | element 10, asphere |
| 17 | -32.443 | d17 | air |  |
| 18 | infinity | 2.6 | 1.51633 / 64.1 | filters and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 1.40916 | 6.0957E-04 | -3.78572E-05 |
| 11 | -1.21032 | -7.12512E-05 | -9.78022E-07 |
| 12 | -5.03009 | 1.36784E-05 | -1.49776E-06 |
| 16 | 0.990801 | -4.50292E-04 | -2.24956E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.731 | mm | 0.0149 | printed | Example 2, tables 10 to 12, in text.md |
| f_2 | focal length | position 2 | 23.542 | mm | 0.0942 | printed | Example 2, tables 10 to 12, in text.md |
| f_3 | focal length | position 3 | 51.618 | mm | 0.206 | printed | Example 2, tables 10 to 12, in text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 15 | 10.702 | mm | 0.02 | printed | below the tables of example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- **Misprint corrected:** the conic constant of surface 16 is printed as 9.90801. With 0.990801 (a
  lost "x 10^-1", as example 3 prints it) the edge rays meet the axis within 0.02 mm; as printed
  they miss it by more than 4 mm in the middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
