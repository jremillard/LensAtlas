# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.25, without intermediate image, 1585 mm long

- lens: US9304408B2/figure-2
- source: US9304408B2
- example: FIG. 2, tables 5 and 6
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
are biconic surfaces with an XY polynomial up to order 6, symmetric in x. They are shifted in y but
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

- Object at a distance of 726.023335 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1). The patent prints a field
  of 26 mm in x and 2 mm in y.
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -1172.300000, x: -1295.000000 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -577.595015 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -1236.400000, x: -1536.200000 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 745.417411 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 2267.500000, x: 1709.200000 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -738.103985 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 1453.100000, x: 1691.600000 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 994.730526 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -3061.000000, x: -3961.700000 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -450.919688 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: 210.148013, x: 383.382688 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 885.694809 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| Kx | 1.053600 | 4.047183 | 2.188445 | 0.130787 | 0.416068 | -0.999069 |
| Ky | 0.787469 | 2.551177 | 13.716154 | 0.004158 | 0.069638 | -1.001702 |
| x^0 y^1 | -7.219074E-04 | -6.558677E-03 | 2.536301E-01 | 1.413720E-02 | -1.950186E-01 | -2.506963E-04 |
| x^2 y^0 | -3.578974E-05 | 3.540129E-04 | 1.786226E-04 | 1.853431E-05 | 4.908498E-04 | -1.093695E-03 |
| x^0 y^2 | -2.128273E-05 | 4.133618E-04 | 4.303983E-04 | 8.632041E-07 | 5.948960E-04 | -2.285463E-03 |
| x^2 y^1 | 7.097815E-10 | -1.904320E-08 | -5.494928E-10 | 2.471907E-09 | -2.711540E-08 | -7.246135E-09 |
| x^0 y^3 | -1.618913E-09 | -3.576692E-08 | 4.116436E-09 | 1.031600E-08 | 1.073427E-08 | -1.030905E-07 |
| x^4 y^0 | -2.252005E-12 | 1.496417E-12 | -2.775915E-11 | 1.594814E-12 | -3.053221E-12 | -7.535621E-11 |
| x^2 y^2 | -3.895991E-12 | 1.864663E-11 | 3.269596E-11 | 1.271047E-13 | -5.601149E-12 | -4.600461E-12 |
| x^0 y^4 | 2.750606E-13 | 3.000005E-12 | 3.121929E-12 | -8.477699E-14 | 4.072326E-13 | -9.217052E-14 |
| x^4 y^1 | -4.464498E-15 | -7.105811E-15 | 2.286620E-14 | 1.841514E-15 | -3.675214E-13 | -2.057821E-13 |
| x^2 y^3 | -4.637860E-16 | 5.293727E-14 | 1.431437E-14 | 1.063273E-15 | 3.165916E-14 | 2.433632E-16 |
| x^0 y^5 | -6.920120E-16 | -1.509974E-14 | -8.016660E-15 | -3.890516E-16 | -1.649353E-15 | 1.627316E-16 |
| x^6 y^0 | -3.637297E-18 | 2.907360E-18 | -8.966865E-17 | -7.937130E-19 | -8.908751E-17 | -1.969282E-17 |
| x^4 y^2 | 2.537830E-18 | 5.694619E-17 | 3.631639E-16 | 4.923627E-18 | -2.427088E-16 | -1.033559E-16 |
| x^2 y^4 | 1.002850E-17 | 8.177232E-17 | -3.150250E-16 | -3.489821E-18 | 2.643106E-16 | 2.086873E-17 |
| x^0 y^6 | -3.044197E-18 | 4.847943E-18 | -7.235944E-18 | -3.625541E-18 | -7.400900E-18 | 1.058816E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -192.238869 | 0 | 0 | 0 | decenter first |
| 3 | 0 | 192.238869 | 0 | 0 | 0 | tilts first |
| 4 | 0 | -192.777551 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 192.777551 | 0 | 0 | 0 | tilts first |
| 7 | 0 | -192.462469 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 192.462469 | 0 | 0 | 0 | tilts first |
| 10 | 0 | -243.767917 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 243.767917 | 0 | 0 | 0 | tilts first |
| 13 | 0 | -164.949143 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 164.949143 | 0 | 0 | 0 | tilts first |
| 16 | 0 | -165.918838 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 165.918838 | 0 | 0 | 0 | tilts first |
| 19 | 0 | -1114.493643 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | -4 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask |  | 0.0625 |  | 0.001 | printed | calculated from the printed values at the wafer |
| ois | distance in y between the middles of the fields on the wafer and on the mask | middle ray | 1114.5 | mm | 0.6 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.05 | printed | text, for the design of figure 2, and true for all three |
| len | distance between mask and wafer | along z | 1585 | mm | 2 | printed | text |

## Printed but not compared

- The spread of the angles of incidence on each mirror, for the design of figure 2. The wavefront
  and distortion, where the patent gives them: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 6.5 um (rms) in the middle of the field and within 6.5 um at its edges and corners. At the
  wafer that is 1.6 um and 1.6 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y, the
  middle ray meets the mask 1114.465 mm beside the middle of the field on the wafer.
- The text of the patent links these tables to another figure. The length of about 1585 mm and the
  shift of 1114.5 mm between the fields, printed in the text, show that they belong to figure 2.
- The rays miss in proportion to the numerical aperture, and the best pictures in x and y lie about
  0.2 mm apart (astigmatism). The printed radii and coefficients are rounded, which may be the
  reason.
- The heading of the table says "distance from the preceding surface". The numbers only fit as
  distances to the next surface.
