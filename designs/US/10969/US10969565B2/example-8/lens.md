# Dot projector lens, 4 lenses, 4 mm

- lens: US10969565B2/example-8
- source: US10969565B2
- example: Example 8, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4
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
| 1 | 0.9545 | 0.611 | 1.6337 / 20.4 | asphere |
| 2 | -14.0366 | 0.4969 | air | asphere |
| 3 | -1.1836 | 0.28 | 1.74 / 47.7 | asphere |
| 4 | 1.1399 | 0.5675 | air | asphere |
| 5 | -2.1723 | 0.3606 | 1.526 / 55.8 | asphere |
| 6 | -1.7141 | 0.068 | air | asphere |
| 7 | -2.0344 | 0.446 | 1.81 / 37.2 | asphere |
| 8 | -1.0563 | -0.3911 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.5592 | 2.0451E-01 | -7.6718E-01 | 1.3377E-01 | 3.0263E+00 | -7.9566E+00 | 0 | 0 |
| 2 | 0 | 3.9981E-01 | -1.2211E+00 | 4.9526E+00 | -1.7683E+01 | 3.8928E+00 | 5.0109E+01 | -4.2296E+01 |
| 3 | 0 | 1.3489E-01 | -7.5732E+00 | 5.2784E+01 | -8.8773E+02 | 9.8831E+03 | -6.1758E+04 | 1.6268E+05 |
| 4 | -23.2762 | 3.0761E+00 | -2.1121E+01 | 2.3813E+02 | -2.9466E+03 | 2.6793E+04 | -1.3781E+05 | 2.9792E+05 |
| 5 | -59.9999 | -6.1013E-01 | 4.1908E+00 | -1.7786E+01 | 5.3101E+01 | -8.4057E+01 | 3.3219E+01 | 4.2226E+01 |
| 6 | 3.9766 | -4.0151E-01 | 2.4365E-01 | 1.8245E+01 | -1.1416E+02 | 3.3874E+02 | -4.9319E+02 | 2.8408E+02 |
| 7 | 3.7315 | -3.4922E-01 | -1.1731E-01 | 1.0731E+01 | -5.9213E+01 | 1.5296E+02 | -1.9217E+02 | 9.2682E+01 |
| 8 | -0.2036 | -5.822E-02 | -2.941E-02 | -8.088E-02 | 1.159E+00 | -4.7132E+00 | 7.4302E+00 | -4.3784E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.08 | printed | Table 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.54 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.526 for 1.54, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004
  mm farther from the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6350, 1.7463, 1.5257, 1.8142) the difference is -0.018 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
