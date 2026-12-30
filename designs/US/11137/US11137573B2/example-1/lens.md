# Dot projector lens, 3 lenses, 3.38 mm

- lens: US11137573B2/example-1
- source: US11137573B2
- example: Example 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.38
- half_field_deg: 8.4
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
- Half field: 8.4 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0619 | 0.9658 | 1.79 / 24.1 | asphere |
| 2 | 0.8063 | 0.5334 | air | asphere |
| 3 | -1.4219 | 0.6143 | 1.53 / 55.9 | asphere |
| 4 | -0.9146 | 0.0779 | air | asphere |
| 5 | -1.1873 | 0.7586 | 1.53 / 55.9 | asphere |
| 6 | -1.0189 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5285 | 1.7403E-01 | 8.547E-02 | -3.7411E-01 | 1.2943E+00 | -2.004E+00 | 1.2411E+00 | -2.5877E-01 |
| 2 | 1.6762 | 5.1397E-01 | 2.0099E+00 | -1.3364E+01 | 3.723E+02 | -3.813E+03 | 2.1958E+04 | -5.2625E+04 |
| 3 | 3.4122 | 3.078E-01 | 1.3245E+00 | 4.4444E+00 | -7.0268E+00 | 4.5587E+01 | -2.1399E+02 | 2.7958E+02 |
| 4 | 0.3234 | 6.4853E-01 | 7.0267E-02 | 3.3372E+00 | -1.137E+01 | 4.6156E+01 | -1.0047E+02 | 8.6258E+01 |
| 5 | 1.3166 | 5.808E-01 | -2.7377E-01 | 2.558E+00 | -8.4375E+00 | 2.6202E+01 | -4.8557E+01 | 3.8617E+01 |
| 6 | -2.1044 | -2.2184E-01 | 1.086E-02 | 5.2973E-02 | -4.0158E-01 | 8.017E-01 | -8.3079E-01 | 2.6656E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.044 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 5 is printed as -1.11873, with one digit more than all
  other numbers. With -1.1873 the printed focal length of the third lens (5.35 mm) and of the whole
  lens come out and the lens is sharp over the whole field; as printed the third lens has 5.93 mm
  and the lens is badly blurred.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.014 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7916, 1.5258, 1.5260) the difference is +0.026 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
