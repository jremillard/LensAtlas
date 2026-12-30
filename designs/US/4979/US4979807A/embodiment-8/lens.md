# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-8
- source: US4979807A
- example: Embodiment 8, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

One light lens with two aspheric surfaces focuses the laser through the cover of an optical disc.
Made for a focal length near 3 mm. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.06.
- Half field: 0.8 degrees.
- Image plane: the back of the disc cover, surface 4.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.58907 | 0.72453 | 1.43569 | asphere |
| 2 | -1.04875 | 0.37486 | air | asphere |
| 3 | infinity | 0.39797 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.127003 | -5.51762E-02 | 3.4487E-01 | -2.28707E+00 | 2.76793E+00 | 2.07984E-01 | -3.71462E+00 | -4.22487E+00 | 2.82318E+00 | 7.16839E+00 | -3.44216E+01 | 1.46476E+00 | 9.28512E+01 | 1.96579E+01 | -2.1032E+02 |
| 2 | -21.7119 | -4.08925E-02 | -4.85729E-01 | -2.57188E-01 | 7.2041E+00 | -1.14365E+00 | -5.90006E+01 | 7.6426E+01 | 2.44134E+01 | -4.96811E+01 | 1.0647E+02 | -5.37079E+01 | 4.31854E+02 | -9.88594E+02 | -6.88877E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.001 | printed | table (F) |
| bf | distance from the last surface to the image |  | 0 | mm | 0.001 | printed | table: working distance WD and cover t |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The sum of the shape uses odd and even powers of the height, from 3 to 16.
- The table was read by an AI from the text of the patent and traced before it was taken.
