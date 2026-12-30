# Dot projector lens, 3 lenses, 4.5 mm, NA 0.18

- lens: US11714266B2/example-1
- source: US11714266B2
- example: Example 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- half_field_deg: 6.9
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
- Half field: 6.9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0105 | 0.5953 | 1.63 / 20.4 | asphere |
| 2 | 4363.97 | 0.3477 | air | asphere |
| 3 | -1.7469 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 1.0478 | 0.944 | air | asphere |
| 5 | -1.2566 | 0.863 | 1.79 / 41.0 | asphere |
| 6 | -1.0098 | -0.3 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9855 | 6.228E-01 | -1.4867E+00 | 5.7317E-02 | 3.5337E+01 | -1.8667E+02 | 4.0521E+02 | -3.4711E+02 |
| 2 | 0.0002 | 9.1582E-01 | -8.9518E-01 | 1.6452E+00 | 7.0438E+01 | -6.6759E+02 | 1.6088E+03 | -1.0509E+03 |
| 3 | 16.4036 | 1.5029E-01 | -1.9782E+01 | 5.2207E+02 | -9.2104E+03 | 8.9922E+04 | -4.6545E+05 | 9.9017E+05 |
| 4 | -5.286 | 9.9159E-02 | 1.1029E+00 | -1.1641E+02 | 1.6263E+03 | -1.2207E+04 | 4.5279E+04 | -6.0913E+04 |
| 5 | 4.4258 | -3.4852E-02 | 9.2948E-02 | -4.6911E+00 | 5.422E+01 | -3.1907E+02 | 9.2835E+02 | -1.1017E+03 |
| 6 | -0.256 | -4.8065E-02 | 1.2099E-02 | -5.2577E-01 | 1.9824E+00 | -4.6553E+00 | 5.455E+00 | -2.7607E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6317, 1.6305, 1.7898) the difference is +0.000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
