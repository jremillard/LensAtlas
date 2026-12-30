# Zoom projection lens, 15 to 30 mm F/1.5, five plastic lenses

- lens: US3972592A/example-1
- source: US3972592A
- example: Example I, in text.md
- type: zoom projection lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5893
- reading: AI

## Description

A cheap zoom lens for a movie or slide projector, by Eastman Kodak. Only one of the six lenses
moves, so the whole lens has to be focused again after zooming. Five lenses are of plastic, two of
them with a hyperbolic surface. From the patent "Zoom projection lens". The light is traced from the
screen to the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the D line of sodium (589.3 nm), the Abbe number is calculated with it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d11 |
|---|---|---|---|---|---|---|
| 1 | 15 | 1.5 | 12.6 | 1.911 | 24.114 | 8.49 |
| 2 | 30 | 1.57 | 6.4 | 25.018 | 1.007 | 9.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.086 | 4 | 1.49168 / 57.4 |  |
| 2 | -324.17 | d2 | air |  |
| 3 | -28.5309960741 | 1.6 | 1.49168 / 57.4 | asphere |
| 4 | 38.425 | d4 | air |  |
| 5 | 31.8695033074 | 3.631 | 1.49168 / 57.4 | asphere |
| 6 | -28.253 | 0.1 | air |  |
| 7 | 9.725 | 5 | 1.49168 / 57.4 |  |
| 8 | -21.155 | 4 | 1.59028 / 30.9 |  |
| 9 | 7.2951 | 1.932 | air |  |
| 10 | 15.403 | 6 | 1.60530 / 43.6 |  |
| 11 | -33.791 | d11 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -2.41830036 |
| 5 | -9.8941031 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15 | mm | 0.15 | printed | text |
| f_2 | focal length | position 2 | 30 | mm | 0.3 | printed | text |
| bf_1 | distance from the last surface to the focus | position 1 | 8.49 | mm | 0.1 | printed | text |
| bf_2 | distance from the last surface to the focus | position 2 | 9.38 | mm | 0.1 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of the two aspheres are 1/C, with the curvatures C = -0.0350496 and 0.03137796 of the
  table.
- The F-numbers are those of the text, 1.50 at the short and 1.57 at the long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
