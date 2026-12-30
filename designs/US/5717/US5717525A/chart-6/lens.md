# Zoom lens with a diffractive front lens, f = 9.21 to 52.49 mm

- lens: US5717525A/chart-6
- source: US5717525A
- example: Chart 6, FIG. 9
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.21 to 52.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Kodak. Rings on the front surface bend the light by diffraction and correct the color
of the front group, so that it needs two lenses and not three. The other groups come from an older
patent, US4934795.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.5876 um, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 0.5876. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | stop diameter | A | B | C |
|---|---|---|---|---|---|
| 1 | 9.21 | 15.02 | 1.094 | 16.292 | 14.44 |
| 2 | 22.18 | 14.97 | 17.352 | 12.384 | 2.092 |
| 3 | 52.49 | 10.65 | 24.745 | 1.05 | 6.031 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.34069 | 3.742 | 1.516 / 64.1 | diffractive |
| 2 | -284.717 | 0.1 | air |  |
| 3 | 30.1125 | 3.494 | 1.603 / 60.7 |  |
| 4 | 64.7687 | A | air |  |
| 5 | 39.3391 | 0.9 | 1.720 / 50.3 |  |
| 6 | 10.6065 | 3.624 | air |  |
| 7 | -13.5214985066 | 0.6 | 1.729 / 54.7 | asphere |
| 8 | 15.0759 | 2.172 | 1.847 / 23.8 |  |
| 9 | -413.708 | B | air |  |
| 10 | 192.162 | 3 | 1.697 / 55.5 |  |
| 11 | -35.4624 | C | air |  |
| 12 | 14.761 | 8.8 | 1.806 / 40.9 |  |
| 13 | -30.601 | 0.524 | air |  |
| 14 | -21.2292139459 | 1 | 1.8145 / 24 | asphere |
| 15 | 11.2181 | 2.212 | air |  |
| 16 | 19.3072 | 6.5 | 1.786 / 43.9 |  |
| 17 | -19.3072 | 5 | air |  |
| 18 | infinity | 7.5 | 1.516 / 64.1 | glass block |
| 19 | infinity | 4 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.9493 | -3.6075E-05 | -8.5039E-07 | 8.56744E-09 | 0 |
| 14 | 0.6695 | -6.0469E-05 | 1.2213E-06 | -7.5038E-09 | 5.3814E-11 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -5.989144415E-04 | -2.7682385655E-08 | 1.724845684E-11 | -6.9381935997E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.21 | mm | 0.0368 | printed | Chart 6 |
| f_2 | focal length | position 2 | 22.18 | mm | 0.0887 | printed | Chart 6 |
| f_3 | focal length | position 3 | 52.49 | mm | 0.21 | printed | Chart 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no glass for surfaces 7 and 14. Their indexes are calculated: 1.7290 and 1.8145
  give the three printed focal lengths (9.218, 22.185, 52.505) and an image that stays in place
  within 0.03 mm. These are five conditions for two numbers. 1.729 is the index of common lanthanum
  crown glasses with the Abbe number 54.7; the Abbe number 24 of the other one is a guess.
- C_2 is printed with a plus sign in chart 6 and with a minus sign in chart 3 for the same front
  group. The minus sign is taken. The difference is too small to decide it with the focal lengths;
  the spots at the long end are a little smaller with it.
- Charts 1 to 5 show the front group and the second group alone. They are parts of a lens without an
  image of their own, and their printed back focus does not follow from the tables, so they are not
  included.
- Stop: the table prints its diameter for each position but not its place. The text describes such
  lenses with the stop in front of the fixed rear group, so the front surface of that group is
  taken. The printed diameters then give F/1.43, F/1.44 and F/2.02, and the text asks for about
  F/2 or faster.
- The table was read by an AI from the text of the patent and traced before it was taken.
