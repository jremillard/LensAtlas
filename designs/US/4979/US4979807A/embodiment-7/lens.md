# Single aspheric lens for optical discs, NA 0.53

- lens: US4979807A/embodiment-7
- source: US4979807A
- example: Embodiment 7, in text.md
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
| 1 | 0.58504 | 0.69611 | 1.43569 | asphere |
| 2 | -1.09048 | 0.40177 | air | asphere |
| 3 | infinity | 0.37468 | 1.58 | disc cover |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.14441 | -7.03088E-02 | 6.28868E-01 | -3.03118E+00 | 2.86223E+00 | 7.23837E-01 | -3.3572E+00 | -7.03758E-01 | 6.75133E+00 | -1.94489E+01 | -3.69454E+01 | 1.06451E+01 | 2.35421E+02 | -1.36762E+02 | -2.23383E+02 |
| 2 | -60 | -2.63826E-01 | -4.77623E-01 | -4.74847E+00 | 2.69878E+01 | 2.20067E+00 | -1.5128E+02 | 1.42145E+02 | 4.61816E+01 | 1.37386E+02 | -3.20966E+02 | -1.14961E+02 | 3.41135E+03 | -6.64098E+03 | 1.7152E+03 |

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
- The text lost the equals sign of K_2: "K_2 -6.00000 x 10^1". The minus sign belongs to the number;
  with it all rays meet in the focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
