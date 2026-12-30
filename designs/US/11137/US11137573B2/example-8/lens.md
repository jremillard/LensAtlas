# Dot projector lens, 3 lenses, 3.57 mm

- lens: US11137573B2/example-8
- source: US11137573B2
- example: Example 8, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.57
- half_field_deg: 8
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
- Half field: 8 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4043 | 0.6748 | 1.53 / 55.8 | asphere |
| 2 | 0.8395 | 0.4667 | air | asphere |
| 3 | 134.3729 | 0.4221 | 1.53 / 55.8 | asphere |
| 4 | -18.3366 | 0.3987 | air | asphere |
| 5 | -2.4465 | 0.9877 | 1.81 / 37.3 | asphere |
| 6 | -1.3813 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.8263 | 7.8499E-01 | -1.0106E+00 | 2.7814E+00 | -5.0633E+00 | 7.5914E+00 | -4.1043E+01 | 6.5116E+01 |
| 2 | -6.6628 | 9.7041E-01 | -4.713E-02 | 5.4882E+00 | -4.6017E+01 | 2.931E+02 | -1.1282E+03 | 1.4964E+03 |
| 3 | -99 | -1.4075E-01 | -5.76E-02 | -5.0503E+00 | 4.1943E+01 | -1.9223E+02 | 4.6447E+02 | -4.8365E+02 |
| 4 | 50 | 4.4525E-01 | -1.3057E+00 | 2.4192E+00 | -2.5876E+00 | 7.9885E-01 | 6.0701E-01 | -3.3933E-01 |
| 5 | -20.3684 | -7.49E-03 | 1.079E-03 | 4.6866E-02 | -1.817E-02 | -1.764E-02 | 1.1582E-02 | -2.01E-03 |
| 6 | -0.0456 | 1.8257E-02 | -5.5E-04 | 3.564E-03 | 3.035E-03 | -1.35E-03 | 7.27E-04 | 4.03E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.046 | printed | Table 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.056 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5270, 1.5264, 1.8146) the difference is +0.020 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
