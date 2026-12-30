# Folded ultra-short-throw projection lens with four mirrors, f/2.4, example 4

- lens: US11029586B2/example-4
- source: US11029586B2
- example: Table 4 (numerical example 4) in text.md
- type: projection lens with mirrors
- elements: 11
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -6.07
- f_number: 2.4
- half_field_deg: 68.8
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens with 11 lenses, a concave and a convex aspheric mirror and two weakly curved folding
mirrors, for a screen 814 mm away. By Canon Kabushiki Kaisha, from the patent "Optical system and
image projection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at a distance of 814 from surface 1.
- Stop: surface 21.
- F-number 2.4 (at the display).
- Half field: 68.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 303.86 | -124.0694438 | mirror | mirror 1, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 96.33 | 95.36 | mirror | mirror 2, asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 4973.04 | -64.7158565 | mirror | folding mirror 1, weakly curved |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 76715.4 | 22.6132749 | mirror | folding mirror 2, weakly curved |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | -57.71 | 7 | 1.621 / 54.9 | element 1, asphere |
| 12 | even asphere | 192.62 | 10.48 | air | asphere |
| 13 | sphere | -79.29 | 7 | 1.487 / 70.2 | element 2 |
| 14 | sphere | -49.03 | 21.19 | air |  |
| 15 | sphere | 302.89 | 7 | 1.85 / 32 | element 3 |
| 16 | sphere | -1973.04 | 18.43 | air |  |
| 17 | sphere | 170.42 | 7 | 1.85 / 32 | element 4 |
| 18 | sphere | 226.93 | 89.2 | air |  |
| 19 | sphere | 61.28 | 7.33 | 1.497 / 81.5 | element 5 |
| 20 | sphere | -167.52 | 4 | air |  |
| 21 | sphere | infinity | 25.61 | air | stop |
| 22 | sphere | -63.08 | 7 | 1.884 / 39.5 | element 6 |
| 23 | sphere | 762.95 | 2 | air |  |
| 24 | sphere | 36.68 | 8.97 | 1.497 / 81.5 | element 7 |
| 25 | sphere | -53.91 | 4.66 | air |  |
| 26 | sphere | -42.52 | 7 | 1.862 / 34.8 | element 8 |
| 27 | sphere | 32.63 | 7 | 1.62 / 58.6 | cemented, element 9 |
| 28 | sphere | 472 | 2 | air |  |
| 29 | sphere | 60.19 | 7 | 1.893 / 20.4 | element 10 |
| 30 | sphere | 534.31 | 24.01 | air |  |
| 31 | even asphere | 709.28 | 7 | 1.541 / 64.6 | element 11, asphere |
| 32 | even asphere | -46.36 | 4.25 | air | asphere |
| 33 | sphere | infinity | 37 | 1.516 / 64 | prism |
| 34 | sphere | infinity | 19.5 | 1.841 / 24.6 | prism |
| 35 | sphere | infinity | 8.5 | air |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.15548E-03 | -6.77744E-07 | -4.32269E-07 | 2.53912E-09 | 2.91982E-11 | -1.51927E-13 | -2.38927E-15 | 6.86086E-19 | 1.00028E-20 | 1.30154E-21 | 1.49287E-23 | 5.01285E-27 | -1.59247E-27 | -2.37347E-30 | 0 |
| 5 | 0 | 0 | 0 | -2.65371E-07 | 0 | 5.31305E-12 | 0 | -5.7754E-16 | 0 | -3.87169E-19 | 0 | 6.64552E-23 | 0 | -5.16972E-27 | 0 | 0 |
| 11 | 0 | 0 | 0 | 3.48552E-06 | 0 | -1.21264E-09 | 0 | 1.90736E-12 | 0 | -6.45143E-16 | 0 | 1.98174E-26 | 0 | -3.31028E-22 | 0 | 0 |
| 12 | 0 | 0 | 0 | 1.61047E-06 | 0 | -1.33342E-09 | 0 | 2.40243E-12 | 0 | -1.37579E-15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 31 | 0 | 0 | 0 | -1.27892E-05 | 0 | -1.25932E-08 | 0 | 4.16382E-11 | 0 | -1.58996E-13 | 0 | 2.35E-16 | 0 | 1.76957E-19 | 0 | -2.56065E-22 |
| 32 | 0 | 0 | 0 | -7.38067E-06 | 0 | -3.35214E-09 | 0 | -1.20997E-11 | 0 | 9.67477E-14 | 0 | -3.85513E-16 | 0 | 7.53107E-19 | 0 | -3.75216E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2.57 | 0 | 0 | decenter first |
| 4 | 0 | 1.2096263 | 1 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 50 | 0 | 0 | decenter first |
| 8 | 0 | 77.125355 | 95 | 0 | 0 | decenter first |
| 10 | 0 | -22.613275 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| L | path length of the middle ray from surface 1 of the patent to the display | sum of the printed spaces without sign | 702.23 | mm | 0.5 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is described from the screen to the display, as in the patent. The real light goes the
  other way.
- The picture lies on one side of the axis only.
- The terms A to P of the patent belong to the powers 2 to 16 of the height.
- The patent prints the angles alpha (2.57, 1.00, 50 and 45 degrees) without telling how they count.
  All readings were tried with real rays: only one gives a sharp picture (2 mm on the screen)
  without keystone error (5 mm of 1540). In it the axis turns by alpha at surfaces 1 and 2 of the
  patent, and by twice alpha at the two folding mirrors. The second folding mirror could turn the
  light to the other side as well; the picture is the same.
- A coordinate break first moves the axes, then turns them about x.
- The magnification is 141 by real rays, as in example 1. Used side: display points with y below 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
