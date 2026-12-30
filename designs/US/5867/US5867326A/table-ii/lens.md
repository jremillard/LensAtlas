# Zoom projection lens for a liquid crystal projector, 9 elements, focal length 0.986 to 1.56

- lens: US5867326A/table-ii
- source: US5867326A
- example: Table II in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.9863 to 1.5621
- f_number: 3.26 to 3.89
- half_field_deg: 26.7 to 17.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and
1 aspheric surface. The focal length is 0.9863 to 1.5621 mm at f/3.26 to 3.89, with a half field of
26.7 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9863 | 34.5 | 3.26 | 26.7 | 0.475 | 0.0966 | 1.996 | -2.13923e-05 |
| 2 | 1.2422 | 34.5 | 3.54 | 21.4 | 0.243 | 0.156 | 2.337 | -0.0005370259 |
| 3 | 1.5621 | 34.5 | 3.89 | 17.3 | 0.056 | 0.207 | 2.777 | -0.003843744 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.525 | 0.065 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 0.46 | 0.476 | air |  |
| 3 | -0.544 | 0.034 | 1.5168 / 64.2 | element 2 |
| 4 | 1.399 | 0.0001 | air |  |
| 5 | 1.326 | 0.088 | 1.70154 / 41.1 | element 3 |
| 6 | -1.326 | d6 | air |  |
| 7 | 1.606 | 0.072 | 1.65844 / 50.8 | element 4 |
| 8 | -2.544 | d8 | air |  |
| 9 | -0.991 | 0.034 | 1.51742 / 52.2 | element 5 |
| 10 | -1.718 | 0.382 | air |  |
| 11 | -3.361 | 0.037 | 1.84666 / 23.8 | element 6 |
| 12 | 2.029 | 0.022 | air |  |
| 13 | 9.748 | 0.083 | 1.62041 / 60.4 | element 7 |
| 14 | -1.063 | 0.002 | air |  |
| 15 | 1.963 | 0.07 | 1.62299 / 58.1 | element 8 |
| 16 | -3.454 | d16 | air |  |
| 17 | 1.367 | 0.132 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 0.113 | air |  |
| 19 | infinity | 0.023 | 1.51633 / 64.1 | cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.474E-01 | 1.967E-01 | 1.5E+00 | 8.929E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 | surfaces 1 to 6 | -1 | mm | 0.025 | printed | parameters after Table II, text.md |
| f_group2 | focal length of group 2 | surfaces 7 to 8 | 1.5 | mm | 0.038 | printed | parameters after Table II, text.md |
| f_group3 | focal length of group 3 | surfaces 9 to 16 | 2.63 | mm | 0.066 | printed | parameters after Table II, text.md |
| f_group4 | focal length of group 4 | surfaces 17 to 18 | 2.64 | mm | 0.066 | printed | parameters after Table II, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are scaled to a focal length of about 1 at the wide-angle end. The patent prints the
  focal lengths of the groups divided by that focal length; they agree with the table within 1.5
  percent.
- Light goes from the screen to the liquid crystal panel in the table. The distance of the screen is
  not printed. 34.5 is taken because the image of the wide-angle end then falls on the last surface,
  the front of the panel; at the other positions it stays there within 0.01.
- The rows 19 and 20 are missing in the table: the text calls this space D20 = Z3. It holds the
  parts that join the light of the three panels. Surfaces after row 16 have a number four higher in
  the patent.
- The table begins with R3, so surface 1 here is R3 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
