# Microscope for masks of extreme ultraviolet lithography, 3 freeform mirrors, 350x in x, 175x in y

- lens: US10606048B2/figure-17
- source: US10606048B2
- example: FIGS. 17 to 19, tables 4 to 6
- type: microscope objective, mirrors
- elements: 3
- surfaces: biconic with XY polynomial, mirror, tilted
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.125 in x, 0.0625 in y
- object_field_mm: 0.2 x 0.4
- wavelength_um: 0.0135
- reading: AI

## Description

A microscope with three freeform mirrors that magnifies 350 times in x and 175 times in y and shows
defects of the masks for extreme ultraviolet lithography, with light of 13.5 nm. By Carl Zeiss SMT,
from the patent "Imaging optical unit for a metrology system for examining a lithography mask". It
looks at masks whose structures are twice as large in y, and gives a picture with equal scales. The
mirrors are biconic surfaces with an XY polynomial up to order 6, symmetric in x.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. The radius cell gives Ry and Rx. The patent numbers the coefficients
  order by order: C2 is y, C3 x^2, C5 y^2, C7 x^2 y, C9 y^3 and so on.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- The axis follows the middle ray: it is turned before each mirror and once more by the same angle
  after it. The patent prints these angles with the other sign, as "bending" ADE. For the object the
  patent prints half of the angle of 8 deg.

## System

- Object at a distance of 0 from surface 1.
- Numerical aperture at the object 0.125 in x and 0.0625 in y.
- Fields, object height in mm as (x, y): (0, 0), (0.1, 0), (0, -0.2), (0, 0.2). The field of the
  patent is 0.2 mm in x and 0.4 mm in y.
- The middle of the light cone at the object is tilted: its slope angle in y is -8 deg.
- Stop: surface 3, an ellipse, twice as wide in x as in y. Its size follows from the numerical
  aperture.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 7.24716E+02 |  |  |
| 2 | coordinate break |  | 0 |  |  |
| 3 | biconic with XY polynomial | y: -5.00484E+02, x: -4.67909E+02 | 0 | mirror | mirror 1, stop |
| 4 | coordinate break |  | -4.57694E+02 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | biconic with XY polynomial | y: 6.99426E+01, x: 6.43558E+01 | 0 | mirror | mirror 2, sign of the x radius corrected, see the notes |
| 7 | coordinate break |  | 1.01615E+03 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | biconic with XY polynomial | y: -7.21895E+02, x: 1.02790E+02 | 0 | mirror | mirror 3 |
| 10 | coordinate break |  | -1.17944E+03 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

| term | surface 3 | surface 6 | surface 9 |
|---|---|---|---|
| Kx | 3.96033E-03 | -1.08126E+01 | -2.01422E+01 |
| Ky | 1.83985E-01 | -1.09933E+01 | -1.46349E+03 |
| x^0 y^1 | 5.44550E-04 | -7.17948E-03 | -1.49574E-03 |
| x^2 y^0 | 1.32948E-04 | 4.19785E-04 | -1.34925E-03 |
| x^0 y^2 | 6.90137E-05 | 5.21390E-04 | 2.30188E-03 |
| x^2 y^1 | -4.35061E-08 | -1.16468E-05 | -3.00552E-06 |
| x^0 y^3 | -4.32437E-08 | -1.10257E-05 | -1.44689E-06 |
| x^4 y^0 | 4.69483E-10 | 4.96057E-06 | 1.95974E-06 |
| x^2 y^2 | 9.04087E-10 | 8.89473E-06 | 2.89533E-06 |
| x^0 y^4 | 4.32473E-10 | 3.99137E-06 | -5.28255E-07 |
| x^4 y^1 | -1.08523E-13 | -1.97866E-09 | -2.08598E-09 |
| x^2 y^3 | -2.14905E-13 | -3.69767E-09 | -5.34575E-09 |
| x^0 y^5 | -1.07610E-13 | -6.34883E-10 | 1.70751E-09 |
| x^6 y^0 | 1.70930E-15 | -4.60986E-09 | 0 |
| x^4 y^2 | 5.10424E-15 | -1.23034E-08 | 0 |
| x^2 y^4 | 5.07732E-15 | -1.09856E-08 | 0 |
| x^0 y^6 | 1.61794E-15 | -3.49828E-09 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 8 | 0 | 0 | decenter first |
| 2 | 0 | 0 | 5 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 5 | 0 | 0 | decenter first |
| 5 | 0 | 0 | -10 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -10 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 2 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 2 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -3.55733 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 350 |  | 2 | printed | text |
| my | magnification | y | 175 |  | 1 | printed | text |

## Printed but not compared

- The error of the wavefront, about 0.045 wavelengths.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays of the full cone meet in the picture within 26 um (rms) in the middle of the
  field and within 29 um at its edges and corners. The picture is limited by diffraction: with this
  small aperture and 0.0135 um the spot of light is about 20 um wide or more. The magnification is
  350.03 in x and 173.98 in y.
- The x radius of mirror 2 is printed as -64.3558 mm. With this sign there is no picture at all.
  With +64.3558 mm it is sharp, so the sign was changed here. The text of the patent says that the
  two radii of mirror 2 have opposite signs, which follows its table.
- A second freeform design with five mirrors (figures 20 to 22) is left out. Its numbers have only
  three digits, and no picture was found with them.
