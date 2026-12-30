# Projector lens 20 times whose lenses shift to straighten a tilted picture

- lens: US5096288A/example-1
- source: US5096288A
- example: the only table (FIG. 9)
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector with liquid crystal panels. If the projector points upward, the picture on
the screen becomes wider at the top. Here two of the six lenses, G4 and G6, shift sideways in the
ratio 5 to 4 and bend the picture back into a rectangle. The table runs from the panel to the
screen. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 77.408 from surface 1.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.48982 | 11.2 | 1.693501 / 53.23 | G1 |
| 2 | -187.4162 | 0.15 | air |  |
| 3 | 48.82848 | 10.6 | 1.712995 / 53.84 | G2 |
| 4 | 97.82147 | 0.15 | air |  |
| 5 | 45.68793 | 10.8 | 1.693501 / 53.23 | G3 |
| 6 | 88.23173 | 1.7 | air |  |
| 7 | 146.12539 | 4.4 | 1.728249 / 28.46 | G4 |
| 8 | 24.25206 | 27.6 | air |  |
| 9 | infinity | 16.35 | air | aperture stop |
| 10 | -53.81325 | 1.8 | 1.698947 / 30.12 | G5 |
| 11 | infinity | 2.3 | air |  |
| 12 | infinity | 6.7 | 1.806098 / 40.95 | G6 |
| 13 | -44.44294 | 2105.14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -20 |  | 0.01 | printed | TABLE 2, whole system |
| magnification_G1 | magnification of lens G1 alone, in its place |  | 2.697 |  | 0.027 | printed | TABLE 2 |
| magnification_G2 | magnification of lens G2 alone, in its place |  | -1.396 |  | 0.014 | printed | TABLE 2 |
| magnification_G3 | magnification of lens G3 alone, in its place |  | 0.295 |  | 0.003 | printed | TABLE 2 |
| magnification_G4 | magnification of lens G4 alone, in its place |  | -1.357 |  | 0.014 | printed | TABLE 2 |
| magnification_G5 | magnification of lens G5 alone, in its place |  | 0.356 |  | 0.004 | printed | TABLE 2 |
| magnification_G6 | magnification of lens G6 alone, in its place |  | -37.176 |  | 0.372 | printed | TABLE 2 |

## Printed but not compared

- Decentering distortion coefficients of the lenses, TABLE 1: see [text.md](../text.md).

## Notes

- The distances of the panel and the screen are not printed. They are calculated from the printed
  magnification of -20. The magnifications of the six single lenses then agree with TABLE 2 too.
- The table prints the glass of the six lenses one below the other, beside the first six surfaces.
  Their order is the order of the lenses.
- For a tilt of the projector by 15 degrees G4 (surfaces 7 and 8) shifts by about 10 mm and G6
  (surfaces 12 and 13) by about 8 mm, text (30). The table holds the position without shift.
- The table was read by an AI from the text of the patent and traced before it was taken.
