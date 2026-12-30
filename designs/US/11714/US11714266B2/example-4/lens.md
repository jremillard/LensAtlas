# Dot projector lens, 3 lenses, 4 mm, NA 0.18

- lens: US11714266B2/example-4
- source: US11714266B2
- example: Example 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4
- half_field_deg: 7.9
- numerical_aperture: 0.18
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens". It throws the pattern of a flat laser chip on the scene for depth sensing. The table starts
at the laser chip; the light leaves the lens nearly parallel. 4 surfaces are aspheric.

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
- Half field: 7.9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8238 | 0.7858 | 1.63 / 20.4 | asphere |
| 2 | 1.0212 | 0.8149 | air | asphere |
| 3 | -0.5111 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | -0.7742 | 0.6603 | air | asphere |
| 5 | -1.4435 | 0.489 | 1.79 / 41.0 |  |
| 6 | -1.0159 | -0.3 | air |  |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1638 | 1.6697E-01 | 4.0416E-02 | -6.257E+00 | 4.9114E+01 | -1.7095E+02 | 2.9038E+02 | -1.9834E+02 |
| 2 | 0.3092 | 6.3221E-01 | 1.625E+01 | -3.5764E+02 | 5.5147E+03 | -4.5326E+04 | 1.9875E+05 | -3.4862E+05 |
| 3 | -3.9809 | -1.6539E+00 | 2.0888E+01 | -6.9103E+01 | 1.1608E+02 | -1.078E+02 | 5.1813E+01 | -9.9543E+00 |
| 4 | -10.139 | -1.607E+00 | 2.0394E+01 | -1.2388E+02 | 7.2683E+02 | -2.8759E+03 | 6.3796E+03 | -5.9302E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.052 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6325, 1.6342, 1.7912) the difference is -0.008 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
