# Dot projector lens, 2 lenses, 3.25 mm, NA 0.2

- lens: US11143843B2/example-4
- source: US11143843B2
- example: Example 4, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.25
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
| 1 | 0.9845 | 1.3511 | 1.53 / 55.8 | asphere |
| 2 | 1.4806 | 0.2723 | air | asphere |
| 3 | -0.8439 | 1.2766 | 1.72 / 54.0 | asphere |
| 4 | -0.9779 | 0.05 | air | asphere |
| 5 | infinity | 1000 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.783 | 1.1124E-01 | -4.3057E-01 | -8.1028E-01 | 9.9211E+00 | -4.6702E+01 | 9.6371E+01 | -8.1338E+01 |
| 2 | 5.2408 | 6.5729E-01 | -9.866E-01 | 5.924E+01 | -6.2664E+02 | 4.4169E+03 | -1.5872E+04 | 3.2887E+04 |
| 3 | 2.7881 | 1.1759E-01 | -3.0969E-01 | 2.476E+01 | -3.0982E+02 | 2.63E+03 | -1.1458E+04 | 2.5222E+04 |
| 4 | -0.0511 | 4.1869E-03 | -2.0027E-03 | 5.8219E-02 | -2.6558E-01 | 6.4642E-01 | -7.6412E-01 | 3.5579E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.042 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.014 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5262, 1.7162) the difference is +0.006 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
