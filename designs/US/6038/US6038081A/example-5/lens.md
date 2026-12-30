# Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.92

- lens: US6038081A/example-5
- source: US6038081A
- example: Example 5 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 52.92
- f_number: 1.66 to 2.92
- half_field_deg: 28.1 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 12 times, with 7 plastic lenses and 8 aspheric
surfaces. The first lens, the biggest one, is plastic too, which makes the zoom light. By Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 1.66 | 28.1 | 0.55 | 22.42 | 8.2 | 8.76 | 2.006289 |
| 2 | 15.87 | not given | not given | 12.86 | 10.11 | 3.62 | 13.34 | 2.00249 |
| 3 | 52.92 | 2.92 | 2.5 | 20.15 | 2.82 | 5.06 | 11.9 | 1.9581 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.398 | 5.5 | 1.5247 / 56 | element 1, asphere |
| 2 | -29.272 | 1.5 | 1.583 / 30 | element 2 |
| 3 | 98.352 | 0.2 | air | asphere |
| 4 | 20.901 | 3.5 | 1.62299 / 58.2 | element 3 |
| 5 | -750.168 | d5 | air |  |
| 6 | 107.432 | 0.55 | 1.7725 / 49.6 | element 4 |
| 7 | 5.084 | 2.75 | air |  |
| 8 | -7.591 | 1 | 1.497 / 56 | element 5, asphere |
| 9 | 7.087 | 2.3 | 1.583 / 30 | element 6 |
| 10 | -23.452 | d10 | air | asphere |
| 11 | 17.778 | 2.55 | 1.497 / 56 | element 7, asphere |
| 12 | -42.863 | d12 | air | asphere |
| 13 | 18.167 | 3.2 | 1.497 / 56 | element 8, asphere |
| 14 | -16.636 | 1.5 | 1.583 / 30 | element 9 |
| 15 | 10.696 | 0.25 | air | asphere |
| 16 | 11.448 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -17.879 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 16.916 | 0 | 1.4047E-07 | -3.603E-08 | 2.9934E-10 | -2.4861E-12 | -1.3571E-15 |
| 3 | 31.43 | 0 | 1.527E-05 | 5.1136E-09 | 3.5733E-10 | -2.2707E-12 | 6.7092E-15 |
| 8 | -1.1265 | 0 | 1.4461E-04 | -3.5132E-06 | -4.4443E-06 | 3.9089E-07 | -1.0312E-08 |
| 10 | -0.011946 | 0 | 4.0145E-05 | -3.9531E-06 | -5.4974E-07 | 2.2483E-08 | 0 |
| 11 | -0.033504 | 0 | -5.2446E-04 | 4.999E-05 | -2.571E-06 | 6.4834E-08 | -6.3403E-10 |
| 12 | -0.2193 | 6.4379E-06 | -5.2042E-04 | 5.5418E-05 | -2.7553E-06 | 6.7425E-08 | -6.4419E-10 |
| 13 | 0.059626 | 0 | -8.8851E-05 | 1.8225E-05 | -9.5154E-07 | 2.1885E-08 | -1.9748E-10 |
| 15 | -4.364 | 0 | 5.3681E-04 | 8.8449E-06 | -9.2724E-07 | 2.9687E-08 | -3.5342E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.02 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 15.87 | mm | 0.02 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 52.92 | mm | 0.02 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 15 and
  not to surface 10: only so is the picture sharp.
- The last asphere is printed for a "5th" surface. It is surface 15, as in the other examples.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
