# Dot projector lens, 4 lenses, 4.25 mm

- lens: US10969565B2/example-9
- source: US10969565B2
- example: Example 9, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.25
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens assembly". It throws the pattern of a flat laser chip on the scene for depth sensing. The table
starts at the laser chip; the light leaves the lens nearly parallel. All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength of the laser, near 0.94 um, partly calculated, see
  Notes. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.47 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0328 | 0.5651 | 1.6337 / 20.4 | asphere |
| 2 | -50.1267 | 0.6226 | air | asphere |
| 3 | -1.0832 | 0.28 | 1.74 / 47.7 | asphere |
| 4 | 1.2237 | 0.5676 | air | asphere |
| 5 | -1.9027 | 0.2983 | 1.526 / 55.8 | asphere |
| 6 | -1.7319 | 0.05 | air | asphere |
| 7 | -2.1769 | 0.4464 | 1.81 / 37.2 | asphere |
| 8 | -1.0282 | -0.2625 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.8272 | 3.6323E-01 | -9.6699E-01 | 1.9994E-01 | 2.8178E+00 | -7.4025E+00 | 0 | 0 |
| 2 | 0 | 4.4282E-01 | -1.381E-01 | -4.5518E+00 | 2.8758E+01 | -1.2061E+02 | 2.1459E+02 | -1.2413E+02 |
| 3 | 0 | 3.3197E-01 | -9.9161E+00 | 1.0597E+02 | -1.7647E+03 | 1.8742E+04 | -1.1157E+05 | 2.8453E+05 |
| 4 | -25.6724 | 3.0244E+00 | -1.9525E+01 | 2.1702E+02 | -2.7327E+03 | 2.5851E+04 | -1.3854E+05 | 3.1237E+05 |
| 5 | -60.0006 | -9.2369E-01 | 7.0146E+00 | -3.5276E+01 | 1.2828E+02 | -2.914E+02 | 3.6266E+02 | -1.7435E+02 |
| 6 | 3.8775 | -3.6876E-01 | -7.52E-03 | 2.3023E+01 | -1.4295E+02 | 4.3183E+02 | -6.6276E+02 | 4.1416E+02 |
| 7 | 3.22 | -3.3232E-01 | -1.4068E-01 | 1.2417E+01 | -7.2617E+01 | 2.0287E+02 | -2.862E+02 | 1.6007E+02 |
| 8 | -0.2111 | -4.656E-02 | -3.661E-02 | -1.103E-02 | 6.6582E-01 | -3.3885E+00 | 6.1323E+00 | -4.2951E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.055 | printed | Table 27 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.54 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.526 for 1.54, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.010
  mm farther from the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6312, 1.7384, 1.5256, 1.8134) the difference is -0.036 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
