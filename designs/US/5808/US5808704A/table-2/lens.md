# Very wide projection lens for a television tube, F/1, field 76 degrees

- lens: US5808704A/table-2
- source: US5808704A
- example: Table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.0
- half_field_deg: 38.0
- wavelength_um: 0.545
- reading: AI

## Description

A lens for a rear projection television set only 40 cm deep, by Hitachi. The screen of 38 inches
stands only 590 mm from the lens. Four of the five elements are plastic. A cooling liquid joins the
last one to the picture tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 545 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 588 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.354 | 7.282 | 1.49345 | asphere |
| 2 | 244.49 | 10.123 | air | asphere |
| 3 | -309.09 | 8.084 | 1.49345 | asphere |
| 4 | -244.49 | 4.277 | air | asphere |
| 5 | 69.329 | 17.9 | 1.62293 |  |
| 6 | -320.9 | 11.9 | air |  |
| 7 | 29173 | 7.425 | 1.49345 | asphere |
| 8 | -112.82 | 26.584 | air | asphere |
| 9 | -41.493 | 3.15 | 1.49345 | asphere |
| 10 | -42 | 10.5 | 1.44712 |  |
| 11 | infinity | 14.6 | 1.53994 | tube face |
| 12 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.5316535 | -2.5776126E-06 | -7.8816131E-10 | 6.5850119E-13 | -1.0956883E-16 |
| 2 | 34.146927 | -8.0990469E-07 | 1.9640913E-09 | -9.1093973E-13 | 2.4847187E-16 |
| 3 | 62.521408 | 4.4556364E-06 | 6.958536E-10 | -1.1262206E-12 | 3.328039E-16 |
| 4 | 38.267715 | 2.6918242E-06 | -1.3990618E-09 | 3.2515814E-13 | 3.4479614E-17 |
| 7 | 0 | -4.1652441E-07 | 8.4109431E-10 | 1.2359575E-13 | 6.8228652E-17 |
| 8 | 6.381813 | 1.7404263E-06 | 1.0631729E-09 | 1.668019E-12 | -4.6138583E-16 |
| 9 | -1.2049306 | -3.4937502E-06 | 1.7553687E-09 | -8.407423E-13 | -2.0862118E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_1 | focal length of the whole lens, with the curved picture surface as last refracting surface and air behind it, divided by the focal length of surfaces 1 and 2 in air |  | 0.23 |  | 0.002 | printed | text behind Table 2 |
| power_2 | focal length of the whole lens, with the curved picture surface as last refracting surface and air behind it, divided by the focal length of surfaces 3 and 4 in air |  | 0.0311 |  | 0.0003 | printed | text behind Table 2 |
| power_3 | focal length of the whole lens, with the curved picture surface as last refracting surface and air behind it, divided by the focal length of surfaces 5 and 6 in air |  | 0.76 |  | 0.006 | printed | text behind Table 2 |
| power_4 | focal length of the whole lens, with the curved picture surface as last refracting surface and air behind it, divided by the focal length of surfaces 7 and 8 in air |  | 0.311 |  | 0.0025 | printed | text behind Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the patent does not print it. The table gives 70.76 mm if the curved picture surface
  counts as the last refracting surface with air behind it, as this company does.
- Proof for the table: the patent prints the powers of the first four lens groups relative to the
  whole lens as 0.230, 0.0311, 0.760 and 0.311. The table gives 0.2309, 0.0311, 0.7595 and 0.3107.
- Surface 9: the text has the conic constant as "-1.2049306 x 10^-6" and A6 as 1.7553687 x 10^-6.
  They are taken as -1.2049306 and 1.7553687 x 10^-9. Surface 7: A6 is printed as 8.4109431 x 10^-9
  and taken as 8.4109431 x 10^-10. With the printed powers of ten the rays leave the lens: the light
  on the axis misses by several mm, now by 0.1 to 0.6 mm.
- At the full opening F/1 the outermost ray on the axis passes surface 3 where its formula ends (39
  mm from the axis).
- The table was read by an AI from the text of the patent and traced before it was taken.
