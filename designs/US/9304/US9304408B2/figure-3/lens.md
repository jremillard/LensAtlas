# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.25, without intermediate image, 1000 mm long

- lens: US9304408B2/figure-3
- source: US9304408B2
- example: FIG. 3, tables 1 and 2
- type: lithography, mirrors
- elements: 6
- surfaces: biconic with XY polynomial, mirror, decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Projection objective for microlithography". The mirrors
are biconic surfaces with an XY polynomial up to order 3, symmetric in x. They are shifted in y but
not tilted. There is no picture in between, so the light meets each mirror at small angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. The radius cell gives Ry and Rx. The patent prints RDY, RDX for the
  radii, CCY, CCX for the conic constants, and the powers of x and y as two numbers "j" and "i-j".
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y on its own. The next vertex follows along the common axis.

## System

- Object at a distance of 708.322803 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1). The patent does not print
  the size of the field, this one is a choice.
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -970.864728, x: -994.977890 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -617.533694 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -859.920276, x: -909.711920 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 583.375491 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 2123.400000, x: 1668.900000 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -593.218566 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 1292.100000, x: 1411.600000 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 648.730180 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -2615.500000, x: -11975.000000 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -403.572644 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: 171.052222, x: 507.844993 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 674.571026 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| Kx | 0.477907 | 2.157360 | 7.435682 | 0.332429 | 58.821858 | -1.006263 |
| Ky | 0.433521 | 2.066084 | 11.575729 | -0.067691 | 0.354474 | -1.000256 |
| x^0 y^1 | -1.160933E-03 | -6.956243E-03 | 1.393833E-01 | 2.827164E-03 | -1.510373E-01 | 1.224307E-02 |
| x^2 y^0 | -2.807756E-05 | 4.069558E-04 | 3.570289E-04 | 3.218435E-05 | 2.929133E-04 | -7.916373E-04 |
| x^0 y^2 | -2.400704E-05 | 4.110308E-04 | 4.726719E-04 | 6.355344E-07 | 3.971921E-04 | -2.757507E-03 |
| x^2 y^1 | -2.727535E-10 | -1.135961E-08 | 4.922014E-08 | 3.212318E-09 | -2.211237E-08 | -3.313700E-08 |
| x^0 y^3 | -1.561712E-09 | -3.068762E-08 | 1.301911E-09 | 3.463152E-09 | 2.084484E-08 | -7.040288E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -91.468948 | 0 | 0 | 0 | decenter first |
| 3 | 0 | 91.468948 | 0 | 0 | 0 | tilts first |
| 4 | 0 | -91.682056 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 91.682056 | 0 | 0 | 0 | tilts first |
| 7 | 0 | -91.059467 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 91.059467 | 0 | 0 | 0 | tilts first |
| 10 | 0 | -155.250886 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 155.250886 | 0 | 0 | 0 | tilts first |
| 13 | 0 | -96.008370 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 96.008370 | 0 | 0 | 0 | tilts first |
| 16 | 0 | -73.556295 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 73.556295 | 0 | 0 | 0 | tilts first |
| 19 | 0 | -656.479198 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | -4 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask |  | 0.0625 |  | 0.001 | printed | calculated from the printed values at the wafer |
| ois | distance in y between the middles of the fields on the wafer and on the mask | middle ray | 656.5 | mm | 0.6 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.05 | printed | text, for the design of figure 2, and true for all three |
| len | distance between mask and wafer | along z | 1000 | mm | 2 | printed | text |

## Printed but not compared

- The spread of the angles of incidence on each mirror, for the design of figure 2. The wavefront
  and distortion, where the patent gives them: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 4.3 um (rms) in the middle of the field and within 4.4 um at its edges and corners. At the
  wafer that is 1.1 um and 1.1 um. The magnification comes out as 1/4.000 in x and 1/4.001 in y, the
  middle ray meets the mask 656.506 mm beside the middle of the field on the wafer.
- The text of the patent links these tables to another figure. The length of about 1000 mm and the
  shift of 656.5 mm between the fields, printed in the text, show that they belong to figure 3.
- The rays miss in proportion to the numerical aperture, and the best pictures in x and y lie about
  0.15 mm apart (astigmatism). The printed radii and coefficients are rounded, which may be the
  reason.
- The heading of the table says "distance from the preceding surface". The numbers only fit as
  distances to the next surface.
