# Dot projector lens, 4 lenses, 4.9 mm

- lens: US10969565B2/example-6
- source: US10969565B2
- example: Example 6, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.9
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
| 1 | 0.8613 | 0.6183 | 1.6337 / 20.4 | asphere |
| 2 | 8.1437 | 0.4999 | air | asphere |
| 3 | -0.5712 | 0.28 | 1.6337 / 20.4 | asphere |
| 4 | 0.8594 | 0.4945 | air | asphere |
| 5 | -2.6071 | 0.3805 | 1.526 / 55.8 | asphere |
| 6 | -1.7515 | 0.05 | air | asphere |
| 7 | -2.126 | 0.5068 | 1.86 / 37.2 | asphere |
| 8 | -1.0716 | -0.4615 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1472 | 7.7309E-01 | -1.2329E+00 | 1.5965E+00 | 6.2851E+00 | -1.3052E+01 | 0 | 0 |
| 2 | 0 | 9.4646E-01 | 5.7194E+00 | -1.0454E+02 | 1.0912E+03 | -5.6163E+03 | 1.2871E+04 | -1.0593E+04 |
| 3 | 0 | 8.1481E-01 | 1.6495E+01 | -1.2105E+03 | 2.5863E+04 | -2.997E+05 | 1.6837E+06 | -3.4325E+06 |
| 4 | -12.1134 | 3.9765E+00 | -2.6956E+01 | 2.7356E+02 | -3.5215E+03 | 3.201E+04 | -1.6161E+05 | 3.4395E+05 |
| 5 | -60 | -3.5554E-01 | 2.6437E+00 | -1.5112E+01 | 7.9214E+01 | -2.3434E+02 | 3.5795E+02 | -2.1981E+02 |
| 6 | 4.365 | -2.367E-02 | -3.0676E+00 | 3.4836E+01 | -1.9511E+02 | 5.7765E+02 | -8.3985E+02 | 4.8062E+02 |
| 7 | 4.1869 | -2.865E-02 | -1.8915E+00 | 1.7194E+01 | -8.4513E+01 | 2.1753E+02 | -2.7457E+02 | 1.3378E+02 |
| 8 | -0.2863 | -2.226E-02 | -1.416E-02 | -4.6485E-01 | 2.4129E+00 | -6.283E+00 | 7.6431E+00 | -3.5857E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.064 | printed | Table 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.54 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.526 for 1.54, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.010
  mm closer to the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6343, 1.6377, 1.5259, 1.8621) the difference is -0.020 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
