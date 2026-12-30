# Scanner lens 300 mm of one piece of glass with two reflections inside, first radius -66.667, 10 mm thick

- lens: US4226500A/embodiments-1-5-9-13-17
- source: US4226500A
- example: Embodiments 1, 5, 9, 13, 17, TABLE 2
- type: laser scanning lens, folded
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 300
- wavelength_um: 0.6328
- reading: AI

## Description

A lens for a laser scanner. It is a single piece of glass. The light enters through one face, is
reflected at the back and again at the front, and leaves through the back. The reflections do most
of the work, so the faces are much flatter than those of an ordinary lens with the same focal
length, and the picture is flatter. In the real scanner the beam runs beside the axis, so that it
misses the silvered parts. The patent gives the same lens for five places of the turning mirror in
front of it. By Canon, from the patent "Scanning optical system with reflective optical element".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say for which wavelength the refractive index holds. 632.8 nm, the usual laser
  of its time, is taken here.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 6, plane.

| position | t1 |
|---|---|
| 1 | 30 |
| 2 | 60 |
| 3 | 90 |
| 4 | 120 |
| 5 | 150 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | t1 | air | entrance pupil, the turning mirror of the scanner |
| 2 | sphere | -66.667 | 10 | 1.5 | surface 1 of the lens, outer part, lets the light in |
| 3 | sphere | -74.786 | -10 | mirror | surface 2 of the lens, silvered part |
| 4 | sphere | -66.667 | 10 | mirror | surface 1 of the lens, silvered part |
| 5 | sphere | -74.786 | 250.2403 | air | surface 2 of the lens, lets the light out |
| 6 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | paraxial | 300 | mm | 1.2 | printed | text before TABLE 2 |

## Printed but not compared

- Third order aberration coefficients (I, II, III, V) of each embodiment, for the focal length 1,
  TABLE 2: spherical aberration 2.84; coma, astigmatism and distortion t1 = 30: -0.61, 0.1, 0.02; t1
  = 60: -0.32, 0, 0.08; t1 = 90: -0.04, -0.03, 0.12; t1 = 120: -0.24, -0.01, 0.17; t1 = 150: 0.53,
  0.07, 0.22.

## Notes

- Position k of the table is embodiment 1 (k = 1), 5 (k = 2), 9 (k = 3), 13 (k = 4), 17 (k = 5).
- The printed coma at t1 = 120, -0.24, is probably a misprint of 0.24: the other places give an
  even row from -0.61 to 0.53.
- Petzval sum for the focal length 1: printed 0.49, from the table 0.49.
- The table was read by an AI from the text of the patent and traced before it was taken.
