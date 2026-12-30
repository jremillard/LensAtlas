# Dot projector lens, 2 lenses, 3.39 mm, NA 0.2

- lens: US11143843B2/example-1
- source: US11143843B2
- example: Example 1, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.39
- half_field_deg: 8.4
- numerical_aperture: 0.2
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

- Object at a distance of 0.55 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Half field: 8.4 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8018 | 0.6483 | 1.79 / 24.1 | asphere |
| 2 | 0.7373 | 1.1871 | air | asphere |
| 3 | -2.1719 | 1.0644 | 1.49 / 81.6 | asphere |
| 4 | -0.9717 | 0.05 | air | asphere |
| 5 | infinity | 1000 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0265 | 6.6779E-02 | -2.1533E-01 | 6.7938E-01 | -3.4057E+00 | 6.8954E+00 | -3.9692E+00 | -4.5296E+00 |
| 2 | 0.3806 | 6.7146E-01 | -6.3408E-01 | 2.515E+01 | -1.3173E+02 | 6.3999E+01 | 2.8529E+03 | -8.0409E+03 |
| 3 | 11.6217 | -6.6496E-02 | -1.0255E-01 | 1.5182E+00 | -1.6356E+01 | 8.5757E+01 | -2.2034E+02 | 2.3336E+02 |
| 4 | 0.0213 | 2.174E-02 | 2.1568E-02 | 8.1556E-04 | 7.4412E-04 | 1.1502E-01 | -1.5533E-01 | 1.1233E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.044 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.020 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7909, 1.4913) the difference is +0.008 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
