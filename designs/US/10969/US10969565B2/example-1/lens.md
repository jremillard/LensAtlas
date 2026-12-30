# Dot projector lens, 4 lenses, 4.5 mm

- lens: US10969565B2/example-1
- source: US10969565B2
- example: Example 1, in text.md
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
- Refractive index is at the working wavelength of the laser, near 0.94 um. The Abbe number is the
  printed one.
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
| 1 | 0.7924 | 0.5878 | 1.63 / 20.4 | asphere |
| 2 | 4.0668 | 0.4773 | air | asphere |
| 3 | -0.7131 | 0.26 | 1.63 / 20.4 | asphere |
| 4 | 0.8912 | 0.527 | air | asphere |
| 5 | -3.6367 | 0.3856 | 1.53 / 56.2 | asphere |
| 6 | -1.7447 | 0.035 | air | asphere |
| 7 | -2.1148 | 0.5573 | 1.76 / 49.6 | asphere |
| 8 | -1.0671 | -0.3465 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2975 | 4.805E-01 | -8.3005E-01 | 1.7007E+00 | 1.3699E+00 | -7.8838E+00 | 0 | 0 |
| 2 | 0 | 4.1027E-01 | 1.4452E+00 | -1.8285E+01 | 1.4913E+02 | -9.1189E+02 | 2.4319E+03 | -2.2519E+03 |
| 3 | 0 | -1.0845E+00 | 1.5981E+00 | -1.6735E+02 | 2.9643E+03 | -3.4588E+04 | 1.5639E+05 | -2.8757E+04 |
| 4 | -15.3262 | 2.9957E+00 | -1.8077E+01 | 2.2344E+02 | -2.864E+03 | 2.8388E+04 | -1.6852E+05 | 4.3326E+05 |
| 5 | -60 | -2.0589E-01 | 2.81E-01 | 1.0381E+01 | -7.6181E+01 | 2.8153E+02 | -4.9059E+02 | 3.2576E+02 |
| 6 | 4.5927 | 1.7615E-01 | -5.6099E+00 | 5.5872E+01 | -2.8463E+02 | 7.7772E+02 | -1.0827E+03 | 6.2231E+02 |
| 7 | 3.7862 | 1.6034E-01 | -3.6484E+00 | 3.2761E+01 | -1.5811E+02 | 4.0391E+02 | -5.2148E+02 | 2.6922E+02 |
| 8 | -0.3875 | -2.1E-04 | -7.851E-02 | 2.2691E-01 | -2.5163E-01 | -8.7662E-01 | 2.197E+00 | -1.4572E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.092 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6345, 1.6318, 1.5258, 1.7584) the difference is -0.036 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
