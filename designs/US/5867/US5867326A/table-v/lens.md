# Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.996 to 1.37

- lens: US5867326A/table-v
- source: US5867326A
- example: Table V in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.99611 to 1.3687
- f_number: 3.3 to 4.11
- half_field_deg: 20.4 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 0.99611 to 1.3687 mm at f/3.3 to 4.11, with a half
field of 20.4 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d10 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.99611 | 51.7 | 3.3 | 20.4 | 0.376 | 0.42 | 0.073 | -8.8738e-06 |
| 2 | 1.168 | 51.7 | 3.67 | 17.3 | 0.196 | 0.438 | 0.372 | -0.001984793 |
| 3 | 1.3687 | 51.7 | 4.11 | 14.8 | 0.042 | 0.447 | 0.722 | -0.004503454 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.873 | 0.058 | 1.80518 / 25.4 | element 1 |
| 2 | 0.771 | 0.092 | air |  |
| 3 | -1.9 | 0.051 | 1.6727 / 32.1 | element 2 |
| 4 | 0.867 | 0.252 | air |  |
| 5 | -17.564 | 0.065 | 1.51823 / 58.9 | element 3 |
| 6 | 1.003 | 0 | air |  |
| 7 | 1.003 | 0.119 | 1.84666 / 23.8 | element 4 |
| 8 | -6.336 | d8 | air |  |
| 9 | 2.623 | 0.09 | 1.70154 / 41.1 | element 5 |
| 10 | -1.918 | d10 | air |  |
| 11 | -0.805 | 0.049 | 1.80518 / 25.4 | element 6 |
| 12 | -1.189 | 0.375 | air |  |
| 13 | -2.665 | 0.052 | 1.80518 / 25.4 | element 7 |
| 14 | 1.701 | 0 | air |  |
| 15 | 1.701 | 0.142 | 1.51633 / 64.1 | element 8 |
| 16 | -0.958 | 0.003 | air |  |
| 17 | 3.967 | 0.072 | 1.65844 / 50.9 | element 9 |
| 18 | -2.287 | d18 | air |  |
| 19 | infinity | 0.727 | 1.51633 / 64.1 | prism |
| 20 | infinity | 1.835 | air |  |
| 21 | 1.018 | 0.098 | 1.5168 / 64.2 | element 10 |
| 22 | infinity | 0.084 | air |  |
| 23 | infinity | 0.017 | 1.51633 / 64.1 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 | surfaces 1 to 8 | -0.91 | mm | 0.023 | printed | parameters after Table V, text.md |
| f_group2 | focal length of group 2 | surfaces 9 to 10 | 1.58 | mm | 0.04 | printed | parameters after Table V, text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 18 | 2.62 | mm | 0.066 | printed | parameters after Table V, text.md |
| f_group4 | focal length of group 4 | surfaces 21 to 22 | 1.96 | mm | 0.049 | printed | parameters after Table V, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are scaled to a focal length of about 1 at the wide-angle end. The patent prints the
  focal lengths of the groups divided by that focal length; they agree with the table within 1.5
  percent.
- Light goes from the screen to the liquid crystal panel in the table. The distance of the screen is
  not printed. 51.7 is taken because the image of the wide-angle end then falls on the last surface,
  the front of the panel; at the other positions it stays there within 0.01.
- The space D20 behind the prism holds the parts that join the light of the three panels.
- The table was read by an AI from the text of the patent and traced before it was taken.
