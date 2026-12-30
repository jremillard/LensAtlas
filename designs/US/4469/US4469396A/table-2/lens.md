# Infrared telescope for thermal cameras with two magnifications, 2.5x state, six lenses

- lens: US4469396A/table-2
- source: US4469396A
- example: Table II, in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a narrower parallel beam comes out. It has two magnifications: a holder with small lenses is
turned around. This is the state of 2.5 times with a wide field; the state of 9 times is the same as
in US4479695A, table V. The large front lens has a slightly aspheric back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C: germanium 4.00322, BS1 (a chalcogenide glass of
  Barr and Stroud) 2.49158.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 19.52 behind surface 12, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 38.25.
- Half field: 9.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.64 | 15.71 | 4.00322 | germanium |
| 2 | 193.98 | 61.95 | air | asphere |
| 3 | 7621.95 | 7.5 | 2.49158 | chalcogenide glass BS1 |
| 4 | 286.13 | 10.19 | air |  |
| 5 | 39.7 | 6.87 | 4.00322 | germanium |
| 6 | 38.1 | 10.32 | air |  |
| 7 | 74.93 | 5.34 | 4.00322 | germanium |
| 8 | 60.96 | 51.99 | air |  |
| 9 | -29.46 | 6.61 | 4.00322 | germanium |
| 10 | -33.02 | 8.26 | air |  |
| 11 | 100.08 | 4.18 | 4.00322 | germanium |
| 12 | 199.2 | 19.52 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.03506E-09 | -1.32841E-13 | -1.62059E-18 | -4.38336E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 19.52 mm behind the last surface | 2.5 |  | 0.06 | printed | text, "a low magnification of x 2.5" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.08 dioptres, and
  the calculated magnification is 2.55.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 46.4 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 15.3 mm.
- The aspheric surface is described by ZC = 1 - (1 - C(CH² + BH⁴ + GH⁶))^½ with B = -2.07 x 10^-9
  and G = 2.93 x 10^-13. This was fitted by computer with powers of H, exact to 0.0001 µm.
- Table I (9 times) is the same telescope as US4479695A/table-5 and is not repeated here.
- The table was read by an AI from the text of the patent and traced before it was taken.
