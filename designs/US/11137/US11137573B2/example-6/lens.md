# Dot projector lens, 3 lenses, 3.61 mm

- lens: US11137573B2/example-6
- source: US11137573B2
- example: Example 6, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.61
- half_field_deg: 7.9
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
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Half field: 7.9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1112 | 0.5184 | 1.74 / 51.2 | asphere |
| 2 | -1.9871 | 0.4871 | air | asphere |
| 3 | -0.9304 | 0.3 | 1.55 / 71.7 | asphere |
| 4 | 1.0504 | 0.7562 | air | asphere |
| 5 | 117.8825 | 0.8875 | 1.55 / 71.7 | asphere |
| 6 | -1.1177 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -9.5345 | 1.196E-03 | 2.4802E-01 | -2.2374E-01 | 5.6552E-01 | -9.9505E-01 |
| 2 | -2.0031 | -3.4922E-01 | 6.0953E-01 | -8.8702E-01 | 1.3545E+00 | -1.2899E+00 |
| 3 | 1.6115 | -1.6735E+00 | 9.3122E+00 | -2.0874E+01 | 2.5616E+01 | 1.0551E+01 |
| 4 | -11.1385 | 3.597E-03 | 4.0683E+00 | -1.3595E+01 | 3.0584E+01 | -3.4256E+01 |
| 5 | -99 | -8.759E-02 | 4.4488E-02 | -1.582E-02 | 1.6401E-02 | 5.963E-03 |
| 6 | -0.2983 | -1.427E-02 | -1E-02 | -3.21E-03 | -4.96E-03 | 2.18E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.047 | printed | Table 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.012 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7410, 1.5446, 1.5469) the difference is +0.008 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
