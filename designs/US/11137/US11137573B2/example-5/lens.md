# Dot projector lens, 3 lenses, 3.54 mm

- lens: US11137573B2/example-5
- source: US11137573B2
- example: Example 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.54
- half_field_deg: 8.1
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

- Object at a distance of 0.5564 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Half field: 8.1 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1973 | 0.5327 | 1.68 / 55.5 | asphere |
| 2 | -1.5553 | 0.5059 | air | asphere |
| 3 | -0.7541 | 0.3 | 1.55 / 71.7 | asphere |
| 4 | 1.3646 | 0.7639 | air | asphere |
| 5 | -4.5098 | 0.6936 | 1.57 / 59.5 | asphere |
| 6 | -0.9765 | 0.05 | air | asphere |
| 7 | infinity | 1000 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -14.0655 | 4.0492E-02 | -6.245E-02 | 3.8444E-01 | -2.4728E-01 | 2.3434E-01 |
| 2 | 0.6552 | -1.8559E-01 | 3.1456E-01 | -1.0484E-01 | -5.276E-02 | 4.3063E-01 |
| 3 | -0.3305 | 1.4242E-01 | 1.9738E+00 | -7.7372E+00 | 1.4805E+01 | -1.69E+01 |
| 4 | 1.7314 | 7.1021E-01 | 1.3595E+00 | -4.3531E+00 | 1.3515E+01 | -1.9659E+01 |
| 5 | 10.4945 | -5.376E-02 | 5.637E-03 | -8.53E-03 | -1.852E-02 | 3.2693E-02 |
| 6 | -0.0747 | 1.914E-03 | 8.16E-04 | -9E-04 | 9.18E-04 | -3.12E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.046 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.066 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6854, 1.5442, 1.5730) the difference is +0.010 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
