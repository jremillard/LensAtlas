# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-5
- source: US4979807A
- example: Embodiment 5, in text.md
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
| 1 | 0.60184 | 0.74541 | 1.43569 | asphere |
| 2 | -0.98504 | 0.36313 | air | asphere |
| 3 | infinity | 0.41237 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.102905 | -4.38646E-02 | 2.29047E-01 | -1.43915E+00 | 1.4243E+00 | -8.84639E-02 | -3.28062E+00 | -3.22736E+00 | 2.19391E+00 | 1.07349E+01 | -2.42251E+01 | 1.0137E+00 | 5.84826E+01 | -9.082E+00 | -1.47296E+02 |
| 2 | -28.3627 | -1.22094E-01 | -4.31884E-01 | -2.69744E-01 | 6.10131E+00 | -9.61272E-01 | -4.60242E+01 | 5.76117E+01 | 2.48523E+01 | -3.54274E+01 | 7.21245E+01 | -3.36718E+01 | 2.69289E+02 | -7.48934E+02 | -5.54106E+02 |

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
