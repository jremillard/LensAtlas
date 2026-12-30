# Infrared telescope for thermal cameras, 9x, four lenses, 8.5 to 11.5 um

- lens: US4479695A/table-1
- source: US4479695A
- example: Table I, in text.md
- type: infrared telescope
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a parallel beam 9 times narrower comes out. Germanium lenses with one lens of chalcogenide glass
against color errors. Very fast inside (about f/0.9) and still sharp because of one slightly
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, printed in the text and table IV: germanium
  4.00322, BS1 (a chalcogenide glass of Barr and Stroud) 2.49158.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 25.34 behind surface 8, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 137.
- Half field: 2.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.4 | 15.71 | 4.00322 | germanium |
| 2 | 204.98 | 59.07 | air | asphere |
| 3 | 1799.7 | 7.5 | 2.49158 | chalcogenide glass BS1 |
| 4 | 300.77 | 82.32 | air |  |
| 5 | -22.88 | 11.94 | 4.00322 | germanium |
| 6 | -29.36 | 0.5 | air |  |
| 7 | 66.25 | 4.25 | 4.00322 | germanium |
| 8 | 199.2 | 25.34 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.27004E-09 | -1.07447E-13 | -1.15377E-18 | -2.74201E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 25.34 mm behind the last surface | 9 |  | 0.05 | printed | text, "a magnification of x 9.0" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel. Rays from 10 to 65 mm height leave within 0.4
  milliradians of parallel; with the other sign of the aspheric terms it would be 11 to 29
  milliradians.
- The table runs from the eye side to the scene. Here it is turned around, so that the light enters
  at surface 1; the signs of the radii are changed.
- The patent describes the aspheric surface by ZC = 1 - (1 - C(CH² + BH⁴ + GH⁶))^½ with B = -2.54 x
  10^-9 and G = 2.45 x 10^-13. This was fitted by computer with powers of H, exact to 0.0001 µm. The
  printed table of the aspheric depth was compared at two heights and agrees within 0.4 µm.
- The printed field of 46.4 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated: the tangent of 23.2 degrees divided by 9.
- The entrance pupil is 9 times the printed pupil of 15.30 mm, rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
