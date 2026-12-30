# Dot projector lens, 2 lenses, 3.13 mm, NA 0.2

- lens: US11143843B2/example-2
- source: US11143843B2
- example: Example 2, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.13
- half_field_deg: 9.1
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
- Half field: 9.1 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1529 | 1.1969 | 1.79 / 24.1 | asphere |
| 2 | 1.578 | 0.5031 | air | asphere |
| 3 | -0.9235 | 1.2 | 1.76 / 49.5 | asphere |
| 4 | -1.0068 | 0.05 | air | asphere |
| 5 | infinity | 1000 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.6149 | -6.6061E-02 | 1.0707E-01 | -5.2668E+00 | 3.3949E+01 | -1.2315E+02 | 2.2354E+02 | -1.6954E+02 |
| 2 | -4.5433 | 6.4678E-01 | -3.78E+00 | 1.1027E+02 | -1.6006E+03 | 1.2745E+04 | -5.2495E+04 | 8.7013E+04 |
| 3 | 2.8479 | -4.7767E-02 | -2.3954E-01 | 3.9808E-01 | -1.7446E+01 | 1.4517E+02 | -7.7484E+02 | 6.7842E+01 |
| 4 | -0.0591 | -2.8044E-03 | 1.5669E-03 | -3.8248E-02 | 1.3579E-01 | -2.9681E-01 | 3.1658E-01 | -1.3674E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.041 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.006 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7914, 1.7605) the difference is -0.008 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
