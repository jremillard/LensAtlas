# Microfilm projection zoom lens, 14.5 to 16.2 times

- lens: US4406522A/example
- source: US4406522A
- example: The only example, tables of the first and second lens group in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 22.1
- magnification: -14.5 to -16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for microfilm readers, by 3M, that adapts the size of the picture without moving
film or screen. Only two lenses move, by 6 mm. The table runs from the film to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The object distances were calculated so that film and screen are 1108.96 mm apart, as printed, and
  the picture is sharp. The patent prints 22.97 to 27.2 mm for the distance between film and lens;
  the calculation gives 22.93 to 27.17 mm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10, 6.84 mm in diameter.
- Aperture: 6.84 mm diameter at the stop.
- Field: object heights up to 25.5.
- Image plane: the screen, at the last thickness.

| position | object distance | d2 | d4 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 22.932 | 9 | 3 | 3 | 9 | 996.038 |
| 2 | 25.043 | 6 | 6 | 6 | 6 | 993.927 |
| 3 | 27.171 | 3 | 9 | 9 | 3 | 991.799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -174.2 | 4 | 1.511/59.8 |  |
| 2 | 271.05 | d2 | air |  |
| 3 | 86.004 | 6.5 | 1.511/59.8 |  |
| 4 | -188.7 | d4 | air |  |
| 5 | 57.73 | 6.5 | 1.719/42.08 |  |
| 6 | 537.113 | 0.7 | air |  |
| 7 | 31.501 | 7.51 | 1.658/57.33 |  |
| 8 | -97.481 | 2.84 | 1.636/35.37 |  |
| 9 | 22.15 | 6.13 | air |  |
| 10 | infinity | 6.94 | air | stop |
| 11 | -15.474 | 3.11 | 1.647/33.8 |  |
| 12 | -52.317 | 6.06 | 1.691/54.8 |  |
| 13 | -23.25 | 0.5 | air |  |
| 14 | -96.513 | 4.7 | 1.67/47.25 |  |
| 15 | -44.524 | d15 | air |  |
| 16 | 188.7 | 6.5 | 1.511/59.8 |  |
| 17 | -86.004 | d17 | air |  |
| 18 | -271.05 | 4 | 1.511/59.8 |  |
| 19 | 174.2 | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | 16.2 |  | 0.0648 | printed | table of the positions, in text.md |
| magnification_2 | magnification | position 2 | 15.3 |  | 0.0612 | printed | table of the positions, in text.md |
| magnification_3 | magnification | position 3 | 14.5 |  | 0.058 | printed | table of the positions, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is the film of 51 mm in diameter. On the side of the screen the half field is 22.1
  degrees.
- R17: the patent prints -217.05. With it the film distance is 24.8 to 29.5 mm instead of the
  printed 22.97 to 27.2 mm. The two outer lenses are mirror images of each other, and with -271.05
  (R2 is +271.05) everything fits, so that is taken.
- The stop is printed twice: 9.13 mm and 6.13 mm behind element 5. Only 6.13 mm gives the printed
  magnifications.
- The text also says 15.35 times for the middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
