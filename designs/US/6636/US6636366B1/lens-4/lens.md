# Single-lens blue-laser disc objective, NA 0.85, f 0.88 mm

- lens: US6636366B1/lens-4
- source: US6636366B1
- example: Tables 28 to 31 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.88
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens with two aspheric faces by Victor Company of Japan (JVC), for discs with a cover
layer of 0.1 mm. The rule of the patent chooses the front radius so that shifted or tilted faces do
little harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.496.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.73 | 1.26 | 1.75 | objective, asphere |
| 2 | -1.791429 | 0.173565 | air | asphere |
| 3 | infinity | 0.1 | 1.62230752 | cover layer of the disc |
| 4 | infinity | -0.0061645 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.9974081 | 1.9868545E-01 | -6.1548457E-03 | 8.0023321E-01 | -2.8911336E+00 | 5.5467879E+00 | -4.4427687E+00 |
| 2 | -189.377 | 1.5351846E+00 | -1.4829258E+01 | 3.3428793E+01 | 1.2625085E+02 | -5.5831863E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.88 | mm | 0.00352 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is only about 1.5 mm wide, for small drives.
- With the printed numbers the wave error is 0.11 waves, more than the 0.006 the patent names for
  its lenses. One digit of A6 or A8 of surface 1 may be wrong, but more than one change would fit,
  so nothing was changed.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.114 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
