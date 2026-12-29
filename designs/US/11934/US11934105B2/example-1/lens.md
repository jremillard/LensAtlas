# Projection optics for extreme ultraviolet lithography, 2 mirrors, 5x, NA 0.4, flat reticle

- lens: US11934105B2/example-1
- source: US11934105B2
- type: lithography, mirrors
- elements: 2
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.4
- magnification: 5
- object_field_mm: 5
- wavelength_um: 0.0135
- example: example 1, table 1 and 2
- surfaces: conic, Zernike
- reading: AI

## Description

Two mirrors with a hole that image a pattern of lines from a reticle onto a wafer, five times
smaller, with extreme ultraviolet light. By Nikon, from the patent "EUV lithography system for dense
line patterning". The shape of the mirrors is a cone section plus the round terms of the Fringe
Zernike polynomials.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the reticle, against the light, as in the patent. Thickness is
  the distance to the next surface along z, negative after a mirror, until the next mirror.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of Zj times the Fringe Zernike polynomial j
  of r/r_norm, in mm. Only the round ones are used: Z1 = 1, Z4 = 2u² - 1, Z9 = 6u⁴ - 6u² + 1, Z16 =
  20u⁶ - 30u⁴ + 12u² - 1 and so on, with u = r/r_norm.

## System

- Object at a distance of 956.8419808 from surface 1.
- Numerical aperture at the object 0.4.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Fields, object height in mm as (x, y): (0, 0), (0, 2.5).
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | Zernike | -1008.104248 | -926.1368984 | mirror | secondary mirror |
| 2 | Zernike | -1070.896603 | 1459.294918 | mirror | primary mirror |
| 3 | sphere | infinity |  |  | image, the reticle |

| term | surface 1 | surface 2 |
|---|---|---|
| K | 0 | -7.71E+00 |
| r_norm | 3.89E+02 | 1.19E+02 |
| order | fringe | fringe |
| Z1 | 3.76E+00 | 4.61E-02 |
| Z4 | 3.86E+00 | -1.36E-02 |
| Z9 | 1.04E-01 | -6.00E-02 |
| Z16 | 3.42E-03 | -3.41E-04 |
| Z25 | 1.22E-04 | -1.65E-05 |
| Z36 | 4.50E-06 | -2.59E-07 |
| Z37 | 1.72E-07 | -4.46E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -5 |  | 0.02 | printed | text, reduction 5x |
| bf | paraxial focus from surface 2 |  | 1459.294918 | mm | 6 | printed | table 1, thickness |

## Printed but not compared

- The error of the wavefront and the plots: see the PDF.
- Semiapertures: 389.33866 of the secondary, 119.1454178 of the primary. They are the normalization
  radii with more digits.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays meet 1463 to 1465 mm behind the primary mirror (1454 to 1456 mm if the longer
  semiapertures above are the normalization radii), printed is 1459.3, because the coefficients are
  printed with three digits only. So this lens tests the surface formula, not the sharpness.
- Table 2 prints one K, -7.71. In the text its column is lost, on the page it stands under the
  primary mirror. With it there the picture is sharp and the magnification is -4.99. On the
  secondary, or on both, there is no picture.
- The patent also gives Z1. It belongs to the shape: with the other terms it brings the middle of
  the surface back to 0.
