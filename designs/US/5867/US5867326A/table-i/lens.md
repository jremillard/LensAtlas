# Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.985 to 1.56

- lens: US5867326A/table-i
- source: US5867326A
- example: Table I in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.98541 to 1.5582
- f_number: 3.5 to 4.47
- half_field_deg: 26.7 to 17.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 0.98541 to 1.5582 mm at f/3.5 to 4.47, with a half
field of 26.7 to 17.3 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d8 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.98541 | 38.3 | 3.5 | 26.7 | 0.464 | 0.216 | 1.981 | 1.14022e-05 |
| 2 | 1.2371 | 38.3 | 3.91 | 21.5 | 0.238 | 0.247 | 2.327 | 0.002319441 |
| 3 | 1.5582 | 38.3 | 4.47 | 17.3 | 0.056 | 0.3 | 2.774 | 0.0005493523 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.803 | 0.088 | 1.62299 / 58.1 | element 1 |
| 2 | -2.063 | 0.002 | air |  |
| 3 | 1.764 | 0.045 | 1.62041 / 60.4 | element 2 |
| 4 | 0.501 | 0.17 | air |  |
| 5 | -0.564 | 0.034 | 1.63854 / 55.4 | element 3 |
| 6 | 1.041 | 0.161 | air |  |
| 7 | 1.623 | 0.075 | 1.60342 / 38 | element 4 |
| 8 | -1.38 | d8 | air |  |
| 9 | 1.653 | 0.069 | 1.63854 / 23.8 | element 5 |
| 10 | -2.077 | d10 | air |  |
| 11 | -0.806 | 0.034 | 1.84666 / 23.8 | element 6 |
| 12 | -1.103 | 0.294 | air |  |
| 13 | -14.473 | 0.037 | 1.80518 / 25.5 | element 7 |
| 14 | 1.709 | 0.019 | air |  |
| 15 | 4.925 | 0.076 | 1.58913 / 61.2 | element 8 |
| 16 | -1.184 | 0.002 | air |  |
| 17 | 7.027 | 0.062 | 1.62041 / 60.4 | element 9 |
| 18 | -1.8 | d18 | air |  |
| 19 | 1.37 | 0.132 | 1.51633 / 64.1 | element 10 |
| 20 | infinity | 0.113 | air |  |
| 21 | infinity | 0.023 | 1.51633 / 64.1 | cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 | surfaces 1 to 8 | -0.98 | mm | 0.025 | printed | parameters after Table I, text.md |
| f_group2 | focal length of group 2 | surfaces 9 to 10 | 1.45 | mm | 0.036 | printed | parameters after Table I, text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 18 | 2.8 | mm | 0.07 | printed | parameters after Table I, text.md |
| f_group4 | focal length of group 4 | surfaces 19 to 20 | 2.64 | mm | 0.066 | printed | parameters after Table I, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the Abbe number 23.8 for the lens L5 with the index 1.63854. That index is
  printed with 55.4 for the lens L3, so 23.8 is probably a copy of the line below. It is kept as
  printed.
- The numbers are scaled to a focal length of about 1 at the wide-angle end. The patent prints the
  focal lengths of the groups divided by that focal length; they agree with the table within 1.5
  percent.
- Light goes from the screen to the liquid crystal panel in the table. The distance of the screen is
  not printed. 38.3 is taken because the image of the wide-angle end then falls on the last surface,
  the front of the panel; at the other positions it stays there within 0.01.
- The rows 19 and 20 are missing in the table: the text calls this space D20 = Z3. It holds the
  parts that join the light of the three panels. Surfaces after row 18 have a number two higher in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
