# Dot projector lens, 4 lenses, 4.5 mm

- lens: US10969565B2/example-7
- source: US10969565B2
- example: Example 7, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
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
| 1 | 0.8792 | 0.5557 | 1.6337 / 20.4 | asphere |
| 2 | 3.5445 | 0.6674 | air | asphere |
| 3 | -0.7276 | 0.28 | 1.6337 / 20.4 | asphere |
| 4 | 1.2129 | 0.4664 | air | asphere |
| 5 | -2.3466 | 0.3157 | 1.526 / 55.8 | asphere |
| 6 | -1.7694 | 0.05 | air | asphere |
| 7 | -2.4112 | 0.4948 | 1.76 / 49.6 | asphere |
| 8 | -1.0141 | -0.3642 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1283 | 4.8361E-01 | -3.2341E-01 | 2.607E-01 | -3.1058E-01 | -9.535E-02 | 0 | 0 |
| 2 | 0 | 4.598E-01 | 4.4671E+00 | -4.1977E+01 | 2.562E+02 | -1.0182E+03 | 2.0564E+03 | -1.5903E+03 |
| 3 | 0 | -1.967E-01 | 1.0073E+01 | -6.5709E+02 | 1.4866E+04 | -1.9436E+05 | 1.3028E+06 | -3.4935E+06 |
| 4 | -21.8715 | 2.4263E+00 | -4.4909E+00 | -1.3788E+02 | 3.0152E+03 | -3.0798E+04 | 1.572E+05 | -3.1835E+05 |
| 5 | -60 | -5.671E-01 | 4.6274E+00 | -3.0735E+01 | 1.7618E+02 | -6.1353E+02 | 1.1174E+03 | -8.179E+02 |
| 6 | 4.6484 | 1.8892E-01 | -1.0114E+00 | 1.0131E+01 | -5.1681E+01 | 1.5016E+02 | -2.2435E+02 | 1.3825E+02 |
| 7 | 2.395 | 1.2243E-01 | -1.3146E+00 | 9.3104E+00 | -4.0508E+01 | 9.3836E+01 | -1.0927E+02 | 5.013E+01 |
| 8 | -0.3236 | -5.08E-03 | -1.0316E-01 | 2.029E-01 | 1.4868E-01 | -2.2665E+00 | 3.962E+00 | -2.2084E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.54 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.526 for 1.54, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.048
  mm closer to the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6326, 1.6334, 1.5258, 1.7591) the difference is -0.034 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
