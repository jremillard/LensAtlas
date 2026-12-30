# Dot projector lens, 3 lenses, 4.5 mm, NA 0.18

- lens: US11714266B2/example-2
- source: US11714266B2
- example: Example 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- half_field_deg: 7
- numerical_aperture: 0.18
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens". It throws the pattern of a flat laser chip on the scene for depth sensing. The table starts
at the laser chip; the light leaves the lens nearly parallel. All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength of the laser, near 0.94 um. The Abbe number is the
  printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.47 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.18.
- Half field: 7 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8989 | 0.6477 | 1.63 / 20.4 | asphere |
| 2 | -9.3343 | 0.2812 | air | asphere |
| 3 | -1.2916 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 0.7953 | 0.9712 | air | asphere |
| 5 | -1.8045 | 0.8499 | 1.79 / 41.0 | asphere |
| 6 | -1.0985 | -0.3 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5046 | 4.9858E-01 | -2.9917E+00 | 1.6295E+01 | -4.8718E+01 | 7.3856E+01 | -5.3254E+01 | 1.4479E+01 |
| 2 | 0 | 2.7309E-01 | -6.0898E+00 | 6.5975E+01 | -4.4049E+02 | 1.5712E+03 | -2.8271E+03 | 2.0424E+03 |
| 3 | 1.9769 | -1.7925E-01 | -1.5357E+01 | 3.3439E+02 | -4.7448E+03 | 3.6273E+04 | -1.3831E+05 | 2.1088E+05 |
| 4 | -2.1392 | 9.5422E-01 | 5.5391E+00 | -1.6355E+02 | 2.6519E+03 | -2.4603E+04 | 1.2868E+05 | -2.8207E+05 |
| 5 | -0.0366 | -9.1875E-02 | 3.9229E-01 | -7.55E+00 | 5.5949E+01 | -2.221E+02 | 4.4207E+02 | -3.5149E+02 |
| 6 | -0.4217 | -3.5125E-02 | 2.1562E-03 | -2.2127E-01 | 7.1048E-01 | -1.3457E+00 | 1.2428E+00 | -4.8025E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.006 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6320, 1.6323, 1.7903) the difference is -0.004 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
