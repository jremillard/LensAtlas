# Dot projector lens, 3 lenses, 4.15 mm, NA 0.18

- lens: US11714266B2/example-5
- source: US11714266B2
- example: Example 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.15
- half_field_deg: 7.6
- numerical_aperture: 0.18
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens". It throws the pattern of a flat laser chip on the scene for depth sensing. The table starts
at the laser chip; the light leaves the lens nearly parallel. 5 surfaces are aspheric.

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
- Half field: 7.6 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9758 | 0.7451 | 1.63 / 20.4 | asphere |
| 2 | 1.7548 | 0.5368 | air | asphere |
| 3 | 100 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 1.0317 | 0.9745 | air | asphere |
| 5 | -2.2004 | 0.4935 | 1.79 / 41.0 |  |
| 6 | -1.0686 | -0.3 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.6881 | 2.5726E-01 | 1.678E+00 | -1.6926E+01 | 8.2251E+01 | -2.3388E+02 | 3.5822E+02 | -2.2847E+02 |
| 2 | 0 | 1.1223E+00 | 5.724E+00 | -9.8574E+01 | 1.5648E+03 | -1.2401E+04 | 4.8386E+04 | -7.141E+04 |
| 3 | -17.6923 | 9.2603E-01 | -8.3332E-01 | -1.6711E+01 | 4.327E+01 | -3.5833E+01 | 1.5093E+00 | 6.8988E+00 |
| 4 | -3.2087 | 1.5415E+00 | -2.1816E+00 | -9.3646E+00 | 1.4328E+02 | -1.779E+03 | 9.6385E+03 | -1.7981E+04 |
| 6 | -0.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.054 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.008 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6337, 1.6325, 1.7918) the difference is -0.022 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
