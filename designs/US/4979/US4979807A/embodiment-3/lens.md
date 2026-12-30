# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-3
- source: US4979807A
- example: Embodiment 3, in text.md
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
| 1 | 0.7021 | 0.7711 | 1.57645 | asphere |
| 2 | -1.92752 | 0.34651 | air | asphere |
| 3 | infinity | 0.39799 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.013338 | 4.99151E-03 | -1.3602E-01 | 7.66103E-02 | -9.98758E-01 | 8.47942E-01 | 6.53046E-01 | -1.26724E+00 | -7.04004E+00 | 1.81251E+01 | -3.67438E+01 | 7.21812E+00 | 5.4103E+01 | 6.80399E+01 | -1.5881E+02 |
| 2 | -50 | 2.98063E-02 | 2.81447E-02 | -4.24791E-01 | -2.09939E-01 | 3.13074E-02 | 2.2137E+00 | -2.02453E+00 | 4.48568E+00 | 7.40823E+00 | 2.97764E+01 | -6.96801E+00 | 2.21248E+02 | -6.51546E+01 | -2.16974E+03 |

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
