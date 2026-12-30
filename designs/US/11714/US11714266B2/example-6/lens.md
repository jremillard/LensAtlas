# Dot projector lens, 3 lenses, 4.49 mm, NA 0.18

- lens: US11714266B2/example-6
- source: US11714266B2
- example: Example 6, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.49
- half_field_deg: 7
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

- Object at a distance of 0.4209 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.18.
- Half field: 7 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0342 | 0.5679 | 1.62 / 23.5 | asphere |
| 2 | 7.6737 | 0.6731 | air | asphere |
| 3 | -1.227 | 0.28 | 1.63 / 20.4 | asphere |
| 4 | 1.2215 | 0.7742 | air | asphere |
| 5 | -2.7467 | 0.7349 | 1.63 / 20.4 | asphere |
| 6 | -0.973 | -0.4134 | air | asphere |
| 7 | infinity | 700 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0621 | 3.5585E-01 | 1.0821E-01 | -7.5441E+00 | 5.5646E+01 | -1.8605E+02 | 3.0848E+02 | -1.9954E+02 |
| 2 | 0 | 2.8387E-01 | 1.1861E+00 | -2.1432E+01 | 2.1541E+02 | -1.0895E+03 | 2.7854E+03 | -2.7894E+03 |
| 3 | -38.456 | -3.0789E+00 | 2.8204E+01 | -3.4321E+02 | 3.1519E+03 | -1.9606E+04 | 7.0687E+04 | -1.0974E+05 |
| 4 | -1.3158 | 3.563E-01 | 2.5123E+00 | -5.0125E+01 | 7.0174E+02 | -5.1555E+03 | 1.9191E+04 | -2.722E+04 |
| 5 | 2.2804 | -6.6418E-02 | -9.3981E-02 | -9.9774E-01 | 9.5321E+00 | -4.5191E+01 | 9.7618E+01 | -8.5088E+01 |
| 6 | -0.3383 | -3.9457E-02 | 6.1801E-02 | -8.5732E-01 | 3.426E+00 | -7.8876E+00 | 9.1688E+00 | -4.4784E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.058 | printed | Table 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.104 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6189, 1.6370, 1.6361) the difference is +0.020 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
