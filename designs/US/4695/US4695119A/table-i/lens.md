# Infrared telescope with a curved window and a scan mirror, two magnifications, 6x state

- lens: US4695119A/table-i
- source: US4695119A
- example: Table I, in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A forward looking infrared system for a vehicle. A dome-like window that is part of the optics, a
flat mirror that turns to scan the scene, and a telescope with two magnifications: a holder with
small lenses is turned around to change them. This is the state with high magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, as printed: germanium 4.00322, zinc selenide
  2.40653.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 19.52 behind surface 13, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 91.8.
- Half field: 4.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113 | 10 | 4.00322 | germanium |
| 2 | 103 | 103 | air |  |
| 3 | infinity | 71 | air | flat fold mirror, unfolded |
| 4 | 114.3 | 10.09 | 4.00322 | germanium |
| 5 | 177.51 | 42.85 | air | asphere |
| 6 | -139.7 | 5.75 | 2.40653 | zinc selenide |
| 7 | -166.09 | 64.8 | air |  |
| 8 | -22.21 | 13.13 | 4.00322 | germanium |
| 9 | -30.48 | 0.5 | air |  |
| 10 | 109.22 | 3.75 | 4.00322 | germanium |
| 11 | 476.46 | 8.5 | air |  |
| 12 | 100.08 | 4.18 | 4.00322 | germanium |
| 13 | 199.2 | 19.52 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 6.15005E-09 | -1.77256E-12 | -2.70861E-17 | -7.72245E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 19.52 mm behind the last surface | 6 |  | 0.12 | printed | text, "a high magnification of x 6.0 and a low magnification of x 1.9" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.41 dioptres, and
  the calculated magnification is 5.89.
- The table calls lens G chalcogenide glass (BS1), but the text says zinc selenide with the index
  2.40653. With zinc selenide the light leaves with 0.4 dioptres or less, with BS1 up to 1.7 in the
  6x state; so the text is right.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The system is folded by the flat mirror at 45 degrees; it is unfolded here. The spherical window
  has its center on the mirror, so turning the mirror changes nothing.
- The aspheric surface is described by ZC = 1 - (1 - C(CH² + BH⁴ + GH⁶))^½ with B = -1.23 x 10^-8
  and G = 3.74 x 10^-12. This was fitted by computer with powers of H.
- The entrance pupil is the magnification times the printed exit pupil of 15.3 mm. The half field is
  calculated from the printed 46.4 degrees at the exit pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.
