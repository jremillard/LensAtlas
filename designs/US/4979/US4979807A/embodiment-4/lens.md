# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-4
- source: US4979807A
- example: Embodiment 4, in text.md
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
| 1 | 0.67962 | 0.61097 | 1.57645 | asphere |
| 2 | -2.54902 | 0.4334 | air | asphere |
| 3 | infinity | 0.37584 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0137686 | 2.49235E-02 | -2.46348E-01 | 1.6519E-01 | -1.11976E+00 | 1.47487E+00 | -3.50309E-02 | -3.79524E+00 | -5.90336E+00 | 3.17133E+01 | -7.08127E+01 | 1.27092E+01 | 1.15587E+02 | 1.50075E+02 | -3.74926E+02 |
| 2 | -45.6598 | 6.18193E-02 | 9.45675E-02 | -1.03845E+00 | 2.51153E-01 | 1.01118E+01 | -2.00478E+01 | -1.74017E+01 | 3.71507E+01 | 6.98481E+01 | 1.12915E+02 | -4.84307E+02 | 3.47351E+02 | -4.12185E+02 | 5.32755E+01 |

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
- The table prints +4.12185 x 10^2 for A_215, the term of power 15 of surface 2. It must be
  negative: then the edge rays meet the focus within 0.00002, with the printed sign they miss it by
  0.044.
- The table was read by an AI from the text of the patent and traced before it was taken.
