# Dot projector lens, 3 lenses, 5 mm, NA 0.18

- lens: US11714266B2/example-7
- source: US11714266B2
- example: Example 7, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5
- half_field_deg: 6.3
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
- Half field: 6.3 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.99 | 0.5676 | 1.62 / 23.5 | asphere |
| 2 | 4.6633 | 0.7783 | air | asphere |
| 3 | -0.817 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 1.1835 | 0.7092 | air | asphere |
| 5 | -3.8348 | 0.6949 | 1.63 / 20.4 | asphere |
| 6 | -0.9529 | -0.5253 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1123 | 3.6665E-01 | 7.1876E-02 | -1.1553E+01 | 9.0243E+01 | -3.0889E+02 | 5.1604E+02 | -3.3432E+02 |
| 2 | -0.0864 | 2.173E-01 | 4.7081E+00 | -7.7795E+01 | 7.298E+02 | -3.629E+03 | 9.2695E+03 | -9.3856E+03 |
| 3 | 1.5309 | -8.7775E-14 | 9.7406E-12 | -3.9537E-10 | 7.788E-09 | -8.0104E-08 | 4.1377E-07 | -8.4744E-07 |
| 4 | 0.6639 | 4.5656E-01 | 1.0651E+00 | -1.7196E+01 | 2.8099E+02 | -2.1539E+03 | 7.7756E+03 | -1.0323E+04 |
| 5 | -1.8808 | -3.7216E-02 | -2.1248E-01 | 1.4819E+00 | -5.7165E+00 | 1.1906E+01 | -1.2614E+01 | 5.3694E+00 |
| 6 | -0.388 | -3.3606E-02 | -2.3352E-02 | -1.3803E-01 | 5.23E-01 | -1.2156E+00 | 1.2708E+00 | -5.5931E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.065 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the conic constant of surface 6 is printed as -0.3380. With -0.3880 the lens
  is sharp over the whole field at the printed distance of the light source; with the printed number
  it is badly blurred. No other change of a single digit does this.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.086 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6181, 1.6366, 1.6336) the difference is +0.024 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
