# Dot projector lens, 2 lenses, 3.33 mm, NA 0.2

- lens: US11143843B2/example-5
- source: US11143843B2
- example: Example 5, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.33
- half_field_deg: 9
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
- Half field: 9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7176 | 1.1292 | 1.53 / 55.8 | asphere |
| 2 | 0.7276 | 0.4505 | air | asphere |
| 3 | -1.3104 | 1.3695 | 1.51 / 63.5 | asphere |
| 4 | -0.8798 | 0.053 | air | asphere |
| 5 | infinity | 10000 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.147 | -1.6234E-01 | 8.7888E-01 | -8.6559E+00 | 3.9419E+01 | -1.0705E+02 | 1.5614E+02 | -9.8248E+01 |
| 2 | -0.0226 | 9.4369E-01 | 4.5172E+00 | -2.5322E+01 | 2.4299E+02 | -1.7173E+02 | 0 | 0 |
| 3 | -44.3554 | -2.8546E+00 | 2.6308E+01 | -2.6771E+02 | 1.699E+03 | -5.8668E+03 | 7.7236E+03 | 0 |
| 4 | -0.2728 | -5.824E-03 | -9.0683E-02 | 6.7866E-01 | -3.0133E+00 | 7.0028E+00 | -8.3009E+00 | 3.8635E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.043 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5268, 1.5087) the difference is +0.004 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
