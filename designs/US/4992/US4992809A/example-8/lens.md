# Viewfinder, 8 elements, angular magnification 0.46 to 1.2

- lens: US4992809A/example-8
- source: US4992809A
- example: Example 8 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.3 to 9.9
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom finder system". It has 8
elements, 5 of the surfaces are aspheric. The angular magnification is 0.46 to 1.2. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|---|
| 1 | 0.46018 | 26.3 | 0.83 | 8.93 | 15.54 |
| 2 | 1.1994 | 9.9 | 5.15 | 0.5 | 19.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.295 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 10.875 | 4.3 | 1.49186 / 57.4 | element 2 |
| 3 | -18.882 | d3 | air | asphere |
| 4 | -11.041 | 1.5 | 1.49186 / 57.4 | element 3 |
| 5 | 2.88 | 1.56 | air | asphere |
| 6 | 6.123 | 2.05 | 1.49186 / 57.4 | element 4 |
| 7 | 23.205 | d7 | air |  |
| 8 | 9.68 | 1.5 | 1.58547 / 29.9 | element 5 |
| 9 | 5 | 2.33 | 1.49186 / 57.4 | element 6 |
| 10 | -7.871 | d10 | air | asphere |
| 11 | 8.96 | 27.32 | 1.49186 / 57.4 | element 7 |
| 12 | infinity | 0.2 | air |  |
| 13 | 18.415 | 2.55 | 1.49186 / 57.4 | element 8, asphere |
| 14 | -18.21 | 15 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.6475739 | 0 |
| 3 | -0.99662223 | 1.0215282E-06 |
| 5 | -1.1043028 | -1.2343793E-05 |
| 10 | -1.4136083 | 2.1809394E-05 |
| 13 | -6.4268915 | -2.7092237E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1 | focal length of surfaces 1 to 3 divided by the focal length of surfaces 1 to 10 | position 1 | 2.374 |  | 0.01 | printed | f_1/f_S after the table of Example 8 in text.md |
| ratio_r11 | radius of surface 11 divided by the focal length of surfaces 11 to 14 |  | 0.46 |  | 0.003 | printed | R_e1/f_e after the table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification. The eyepiece starts at surface 11, a glass block for the
  prisms that turn the image upright; the real image lies in front of it.
- The eye, 15 mm behind the last surface, is a choice: its place is not printed. The table names an
  exit pupil of 4 mm diameter.
- With the printed numbers the light leaves with 0, -0.023 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
