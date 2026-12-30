# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-2
- source: US4979807A
- example: Embodiment 2, in text.md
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
| 1 | 0.69795 | 0.7326 | 1.57645 | asphere |
| 2 | -2.04045 | 0.36326 | air | asphere |
| 3 | infinity | 0.3996 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.016687 | 6.00268E-03 | -1.75527E-01 | 5.743E-02 | -8.91824E-01 | 8.38701E-01 | 4.44347E-01 | -1.12904E+00 | -6.50903E+00 | 1.72591E+01 | -3.51144E+01 | 7.77967E+00 | 4.9741E+01 | 6.30945E+01 | -1.55214E+02 |
| 2 | -20.4779 | 4.48359E-02 | 1.17807E-01 | -2.7355E-01 | 2.33495E-03 | -4.14235E-01 | 2.14899E+00 | -6.16208E+00 | 3.41262E+00 | 1.04277E+01 | 2.84796E+01 | -2.8476E+01 | 1.90557E+02 | -1.39967E+02 | -1.14889E+03 |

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
