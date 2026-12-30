# Dot projector lens, 3 lenses, 4.5 mm, NA 0.22

- lens: US11714266B2/example-3
- source: US11714266B2
- example: Example 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- half_field_deg: 7
- numerical_aperture: 0.22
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
- Numerical aperture at the object 0.22.
- Half field: 7 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0933 | 0.6217 | 1.63 / 20.4 | asphere |
| 2 | -3.8958 | 0.3413 | air | asphere |
| 3 | -1.0038 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 1.4374 | 0.8878 | air | asphere |
| 5 | -1.7029 | 1.0992 | 1.79 / 41.0 | asphere |
| 6 | -1.1984 | -0.2 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.3734E-01 | -1.7212E+00 | 9.6981E+00 | -3.3003E+01 | 5.9778E+01 | -5.163E+01 | 1.5061E+01 |
| 2 | -0.022 | 4.7602E-01 | -1.945E+00 | 2.1787E+01 | -1.4074E+02 | 4.5495E+02 | -7.473E+02 | 5.0504E+02 |
| 3 | -4.3304 | 1.1546E+00 | -7.6304E+00 | 4.3724E+01 | -4.6064E+02 | 3.0014E+03 | -1.0016E+04 | 1.3697E+04 |
| 4 | 0 | 1.892E+00 | 3.519E-01 | -5.9719E+01 | 5.1582E+02 | -2.0309E+03 | 3.8356E+03 | -2.8007E+03 |
| 5 | 1.0143 | -3.5628E-02 | 2.5174E-01 | -3.5535E+00 | 2.0147E+01 | -6.1586E+01 | 9.4448E+01 | -5.8285E+01 |
| 6 | -0.5063 | -2.8717E-02 | -7.5826E-03 | -4.5109E-02 | 8.7442E-02 | -1.2221E-01 | 8.2861E-02 | -2.6448E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6317, 1.6358, 1.7901) the difference is +0.006 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
