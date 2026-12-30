# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-1
- source: US4979807A
- example: Embodiment 1, in text.md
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
| 1 | 0.7195 | 0.80271 | 1.57645 | asphere |
| 2 | -1.7166 | 0.32109 | air | asphere |
| 3 | infinity | 0.42811 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0183127 | 6.13521E-03 | -1.75084E-01 | 1.10047E-01 | -7.75959E-01 | 4.82531E-01 | 3.91327E-01 | -1.23485E+00 | -4.27468E+00 | 1.19932E+01 | -1.78222E+01 | -8.13893E-01 | 2.02031E+01 | 2.65724E+01 | -5.21685E+01 |
| 2 | -15.9047 | 4.7541E-02 | 9.54095E-02 | 2.99007E-01 | -1.66104E+00 | -1.43306E+00 | 3.61485E+00 | -4.45362E+00 | 1.52907E+00 | 6.43103E+01 | 3.78247E+01 | 5.65608E+01 | 8.57628E+01 | -1.41495E+03 | -8.63734E+02 |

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
