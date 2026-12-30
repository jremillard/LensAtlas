# Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.997 to 1.38

- lens: US5867326A/table-iii
- source: US5867326A
- example: Table III in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.99693 to 1.3758
- f_number: 3.82 to 4.76
- half_field_deg: 20.1 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 0.99693 to 1.3758 mm at f/3.82 to 4.76, with a
half field of 20.1 to 14.7 degrees. The table gives 3 positions.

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
| 1 | 0.99693 | 38.1 | 3.82 | 20.1 | 0.296 | 0.323 | 0.073 | -1.19771e-05 |
| 2 | 1.1688 | 38.1 | 4.26 | 17.2 | 0.158 | 0.332 | 0.358 | -0.001807478 |
| 3 | 1.3758 | 38.1 | 4.76 | 14.7 | 0.04 | 0.337 | 0.699 | -0.01061991 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.07 | 0.058 | 1.80518 / 25.5 | element 1 |
| 2 | 0.593 | 0.058 | air |  |
| 3 | 1.931 | 0.058 | 1.68893 / 31.2 | element 2 |
| 4 | 0.587 | 0.304 | air |  |
| 5 | -1.602 | 0.058 | 1.51823 / 58.9 | element 3 |
| 6 | 0.76 | 0 | air |  |
| 7 | 0.76 | 0.097 | 1.84666 / 23.8 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | 2.012 | 0.075 | 1.70154 / 41.1 | element 5 |
| 10 | -1.566 | d10 | air |  |
| 11 | -0.678 | 0.044 | 1.69895 / 30 | element 6 |
| 12 | -1.584 | 0.262 | air |  |
| 13 | -2.213 | 0.047 | 1.80518 / 25.5 | element 7 |
| 14 | 1.567 | 0 | air |  |
| 15 | 1.567 | 0.115 | 1.5168 / 64.2 | element 8 |
| 16 | -0.772 | 0.003 | air |  |
| 17 | 4.436 | 0.076 | 1.65844 / 50.8 | element 9 |
| 18 | -1.549 | d18 | air |  |
| 19 | infinity | 0.58 | 1.51633 / 64.1 | prism |
| 20 | infinity | 1.832 | air |  |
| 21 | 1.016 | 0.098 | 1.5168 / 64.2 | element 10 |
| 22 | infinity | 0.084 | air |  |
| 23 | infinity | 0.017 | 1.51633 / 64.1 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 | surfaces 1 to 8 | -0.82 | mm | 0.021 | printed | parameters after Table III, text.md |
| f_group2 | focal length of group 2 | surfaces 9 to 10 | 1.26 | mm | 0.032 | printed | parameters after Table III, text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 18 | 2.6 | mm | 0.065 | printed | parameters after Table III, text.md |
| f_group4 | focal length of group 4 | surfaces 21 to 22 | 1.96 | mm | 0.049 | printed | parameters after Table III, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints D15 = 0.155. The third group then has the focal length 2.34, but the text prints
  2.60, and the screen would be only 7 away. With 0.115 the screen distance is 38, as in the other
  examples, and the third group has the focal length 2.58, so 0.115 is used.
- The numbers are scaled to a focal length of about 1 at the wide-angle end. The patent prints the
  focal lengths of the groups divided by that focal length; they agree with the table within 1.5
  percent.
- Light goes from the screen to the liquid crystal panel in the table. The distance of the screen is
  not printed. 38.1 is taken because the image of the wide-angle end then falls on the last surface,
  the front of the panel; at the other positions it stays there within 0.01.
- The space D20 behind the prism holds the parts that join the light of the three panels.
- The table was read by an AI from the text of the patent and traced before it was taken.
