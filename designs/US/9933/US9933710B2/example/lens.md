# EUV projection lens with six freeform mirrors, 4x in x and 8x in y

- lens: US9933710B2/example
- source: US9933710B2
- example: tables 1 to 3
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: near
- wavelength_um: 0.0135
- reading: AI

## Description

A projection lens for chip making with extreme ultraviolet light, by Carl Zeiss SMT, from the patent
"Projection exposure method and projection exposure apparatus". It has six freeform mirrors. It
makes the picture of the mask 4 times smaller in x and 8 times smaller in y. The table starts at the
wafer and goes against the light, as in the patent, so here the picture is 4 and 8 times larger. The
last mirror, M6, has a hole for the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- XY polynomial: the sum of the coefficients times (x / r_norm)^i (y / r_norm)^j is added to the
  conic with the radius and K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.5.
- Fields, object height in mm, as (x, y): (0, 0), (0, 1), (0, -1), (13, 0), (13, 1).
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 852.884 | air | image plane of the patent, here the object |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -889.919 | 0 | mirror | mirror M6 |
| 4 | coordinate break |  | -802.884 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -219.761 | 0 | mirror | mirror M5 |
| 7 | coordinate break |  | 1800.787 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -999.946 | 0 | mirror | mirror M4 |
| 10 | coordinate break |  | -434.619 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | -1033.356 | 0 | mirror | mirror M3 |
| 13 | coordinate break |  | 483.832 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 2464.083 | 0 | mirror | mirror M2 |
| 16 | coordinate break |  | -947.116 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | 1323.688 | 0 | mirror | mirror M1 |
| 19 | coordinate break |  | 1047.116 |  |  |
| 20 | sphere | infinity |  |  | mask plane of the patent, here the image |

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 15 | surface 18 |
|---|---|---|---|---|---|---|
| K | 3.303831E-03 | 2.041437E-02 | -1.056546E-01 | 5.744686E-01 | -3.325393E+02 | -1.583030E-02 |
| r_norm | 2.899772E+02 | 6.300046E+01 | 2.064580E+02 | 8.132829E+01 | 7.472082E+01 | 1.311311E+02 |
| x^2 y^0 | 1.106645E+00 | 4.620513E+00 | 1.065419E+00 | 3.551408E-01 | 3.277030E-01 | -2.811984E-02 |
| x^0 y^2 | 1.316656E+00 | 4.632819E+00 | 2.089523E+00 | 2.123536E+00 | 1.609563E+00 | -4.135835E-01 |
| x^2 y^1 | -6.987016E-02 | 6.244905E-02 | 2.322141E-01 | 2.013521E-01 | -6.948142E-01 | -3.866470E-02 |
| x^0 y^3 | -1.544816E-01 | -2.303227E-01 | -2.158981E-01 | -1.210907E-02 | 3.694447E-01 | -1.853273E-02 |
| x^4 y^0 | 3.297744E-02 | 9.371547E-02 | 7.579352E-02 | 5.478320E-02 | 1.369729E-01 | 1.349339E-03 |
| x^2 y^2 | 6.476911E-02 | 1.671737E-01 | 8.744751E-02 | 7.482002E-02 | 1.984843E-01 | 3.032808E-03 |
| x^0 y^4 | 5.431530E-02 | 7.743085E-02 | 2.360575E-01 | 8.327949E-02 | -1.227576E-01 | -2.824781E-03 |
| x^4 y^1 | -7.040479E-04 | 4.607809E-03 | 3.961681E-03 | -2.048831E-03 | -4.568931E-02 | -4.300195E-04 |
| x^2 y^3 | -6.159827E-03 | -1.034287E-02 | 9.782459E-03 | -4.029059E-03 | -1.713508E-02 | -6.501645E-04 |
| x^0 y^5 | -4.061987E-03 | -3.840440E-03 | -1.297054E-01 | -1.415756E-02 | 6.185385E-03 | 3.144628E-03 |
| x^6 y^0 | 1.398226E-03 | 3.085471E-03 | 6.847894E-03 | 1.998416E-04 | -1.834856E-02 | 6.906841E-05 |
| x^4 y^2 | 2.977799E-03 | 8.906352E-03 | 6.372742E-03 | -1.979383E-03 | -3.309794E-02 | 5.274081E-05 |
| x^2 y^4 | 4.433992E-03 | 8.678073E-03 | -2.569810E-02 | -5.943296E-03 | -5.169942E-02 | -1.330272E-03 |
| x^0 y^6 | 1.255594E-03 | 1.683572E-03 | 9.106731E-02 | 1.246118E-03 | -1.603819E-01 | -1.363317E-02 |
| x^6 y^1 | 2.969767E-04 | 1.881484E-04 | 1.342374E-03 | 1.584327E-04 | 7.876367E-03 | -2.377257E-05 |
| x^4 y^3 | -2.820109E-04 | -1.123168E-03 | -5.896992E-03 | -3.187207E-04 | -1.244804E-02 | -2.251271E-04 |
| x^2 y^5 | -3.654895E-04 | -5.949903E-04 | 1.660704E-03 | -5.566691E-04 | -5.746055E-02 | -9.996573E-04 |
| x^0 y^7 | 8.966891E-05 | -3.952323E-04 | -3.764049E-02 | -1.399787E-03 | -3.870909E-02 | 4.001012E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -51.252 | -0.323 | 0 | 0 | decenter first |
| 4 | 0 | 51.252 | 0.323 | 0 | 0 | tilts first |
| 5 | 0 | -99.408 | -7.067 | 0 | 0 | decenter first |
| 7 | 0 | 99.408 | 7.067 | 0 | 0 | tilts first |
| 8 | 0 | 123.654 | 2.444 | 0 | 0 | decenter first |
| 10 | 0 | -123.654 | -2.444 | 0 | 0 | tilts first |
| 11 | 0 | 215.631 | -10.483 | 0 | 0 | decenter first |
| 13 | 0 | -215.631 | 10.483 | 0 | 0 | tilts first |
| 14 | 0 | 528.818 | -16.94 | 0 | 0 | decenter first |
| 16 | 0 | -528.818 | 16.94 | 0 | 0 | tilts first |
| 17 | 0 | 512.855 | -3.488 | 0 | 0 | decenter first |
| 19 | 0 | -512.855 | 3.488 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification in x, wafer to mask | fields (0, 0) and (13, 0) | 4 |  | 0.01 | printed | paragraph 65, 1/4 in the direction of the light |
| m2 | magnification in y, wafer to mask | fields (0, 1) and (0, -1) | 8 |  | 0.01 | printed | paragraph 65, 1/8 in the direction of the light |

## Printed but not compared

- Aberration charts for a turn of the mask and the wafer, FIG. 4 to 11. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With an aperture of 0.5 at the wafer the picture is sharp to 0.005 mm RMS at the mask,
  which is about 0.001 mm at the wafer.
- The patent gives the shift and the turn of each mirror in the axes of the wafer. So each mirror
  stands between two coordinate breaks, and the second one undoes the first. The signs of the turns
  are reversed here, because the patent uses the way of the program CODE V, where a positive turn
  moves the z axis towards +y.
- The patent does not print the numerical aperture, the size of the field or the place of the stop
  of this design. 0.5, mirror M6 as the stop and a field of 26 by 2 mm are chosen here. The picture
  stays sharp with them. The wavelength is 13.5 nm. There are only mirrors, so the wavelength does
  not matter for the rays.
- The coefficients have many small numbers. Do not round them.
- The hole in M6 is not in the tables. The light on its way to M5 is not checked for it here.
- Three numbers are taken from the later patent US10007187B2 of the same family, whose first design
  (its FIG. 2) is this one. K of mirror 4 is printed here as 5.7446686E-01 (one digit too many), x^4
  y^1 of mirror 3 as 3.61681E-03 (one digit too few) and x^4 y^2 of mirror 2 as 8.906362E-03. The
  later patent prints 5.744686E-01, 3.961681E-03 and 8.906352E-03, and its numbers give a sharper
  picture: 4.1 um (rms) at the mask in the middle of the field.
