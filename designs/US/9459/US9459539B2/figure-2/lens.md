# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 8x, NA 0.6

- lens: US9459539B2/figure-2
- source: US9459539B2
- example: FIG. 2, table 1 of the text
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.6
- magnification: 0.125
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer, eight times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical unit for a projection exposure
apparatus". The mirrors are XY polynomials up to order 13, symmetric in x, and each is shifted and
tilted. The light goes up and down between two groups of mirrors, mirrors 1, 3, 5, 7 and 8 near the
wafer and mirrors 2, 4 and 6 near the mask, so it meets most mirrors nearly head-on. The last mirror
has a hole for the light, so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent lists the powers in the columns m (for x) and n (for y).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and turned about x on its own, and then the axes go back. The y and z
  of the patent count from the middle of the mask. The printed tilts have the same sign as here.
- The patent turns the z axis around at each mirror, so that it follows the light. LensAtlas keeps
  one direction. So the radius and all coefficients of the mirrors 2, 4, 6 and 8 have the opposite
  sign of the patent here. The first two coefficients of mirror 2, for example, are printed as
  1.172528E-03 and 3.754301E-05, the radius as 4975.610285.

## System

- Object at a distance of 1803.698247 from surface 1. The object is the mask.
- Numerical aperture at the object 0.075.
- Fields, object height in mm as (x, y): (0, 0), (52, 0), (0, -8), (0, 8). The field of the wafer is
  13 mm in x and 2 mm in y.
- The middle of the light cone at the mask is tilted, so that it meets the wafer at a right angle:
  its slope angle in y is -6.036 deg.
- Stop: not given as one surface. Mirror 8 limits the light in y and mirror 3 in x. No size is
  given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2950.842075 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -1453.541515 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -4975.610285 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1453.39132 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -6366.110078 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -1453.547442 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -7830.28291 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1453.516353 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -5877.359738 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -1453.286626 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 3793.35402 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 1638.189234 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | 641.834011 | 0 | mirror | mirror 7 |
| 21 | coordinate break |  | -493.109 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 617.405394 | 0 | mirror | mirror 8 |
| 24 | coordinate break |  | 558.444407 |  |  |
| 25 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 2.031957 | 0.020944 |
| x^2 y^0 | -7.381224E-05 | -1.172528E-03 | -7.556204E-05 | 5.644739E-05 | 4.320816E-05 | 3.584710E-05 | -3.811994E-04 | -4.165009E-05 |
| x^0 y^2 | -9.208568E-06 | -3.754301E-05 | -2.219463E-05 | -1.733089E-04 | -5.591985E-05 | 1.285689E-05 | 2.789377E-04 | 1.860402E-06 |
| x^2 y^1 | 2.727501E-09 | 9.292232E-08 | -6.784310E-08 | 1.324454E-07 | 1.185655E-08 | -4.864183E-09 | -1.229839E-06 | 6.934534E-08 |
| x^0 y^3 | -5.407935E-09 | 5.488799E-08 | 1.026298E-07 | 6.773727E-07 | 2.620997E-08 | 1.082639E-08 | 4.468617E-07 | 3.254154E-08 |
| x^4 y^0 | -1.181461E-11 | -4.107539E-09 | 3.605526E-11 | 5.061693E-11 | 2.157625E-11 | 5.813120E-12 | 5.911157E-10 | -2.472753E-11 |
| x^2 y^2 | -1.613525E-11 | -6.744130E-10 | 2.385286E-11 | 1.200615E-10 | 3.199578E-11 | 1.075859E-11 | -1.383762E-10 | -1.024964E-11 |
| x^0 y^4 | 3.162780E-11 | 6.058593E-10 | 4.241097E-10 | -3.085973E-10 | 2.120347E-11 | 4.714616E-12 | 9.585516E-10 | 1.529659E-11 |
| x^4 y^1 | 6.612387E-16 | 1.897817E-12 | -3.987511E-14 | -1.265610E-13 | 6.214673E-15 | 3.412727E-15 | -6.399622E-12 | 7.042391E-14 |
| x^2 y^3 | -2.198859E-15 | 2.713492E-14 | 4.342494E-14 | -8.238005E-14 | 4.728410E-14 | 3.085447E-14 | -2.035731E-12 | 1.728025E-13 |
| x^0 y^5 | 1.071796E-14 | 2.460968E-13 | 7.978910E-13 | -2.426347E-12 | 2.336536E-14 | 1.219062E-14 | 3.246251E-12 | 5.934669E-14 |
| x^6 y^0 | -2.071588E-18 | -3.238261E-14 | 3.578675E-17 | -5.989400E-18 | 6.219341E-18 | 1.541569E-18 | 8.401655E-15 | -1.895237E-17 |
| x^4 y^2 | -4.517917E-18 | -6.715560E-15 | 2.881052E-17 | 2.356720E-16 | 3.420879E-17 | 3.039888E-17 | 8.857784E-16 | -2.814341E-17 |
| x^2 y^4 | 5.653850E-19 | 3.287170E-15 | 1.939193E-16 | 2.393190E-16 | 5.155667E-17 | 2.528659E-17 | 2.860029E-14 | 4.987536E-17 |
| x^0 y^6 | -5.442037E-17 | -3.797802E-15 | 1.875164E-15 | 2.719366E-14 | 2.011524E-17 | -1.410728E-17 | 4.047763E-14 | 2.858511E-17 |
| x^6 y^1 | 9.701015E-23 | 4.878901E-17 | -3.804973E-20 | 8.530898E-20 | 9.540714E-21 | 1.432656E-20 | -7.051564E-17 | 1.060223E-19 |
| x^4 y^3 | -5.366992E-22 | 5.560271E-18 | 6.860176E-20 | -5.595268E-19 | 7.638480E-20 | 1.306859E-19 | -1.705021E-16 | 3.526346E-19 |
| x^2 y^5 | 1.331189E-20 | 9.099685E-18 | 6.138495E-19 | -8.543170E-18 | 7.539325E-20 | 1.199295E-19 | -2.489109E-16 | 2.980265E-19 |
| x^0 y^7 | 5.685822E-20 | -2.278574E-18 | 4.831172E-18 | -1.577960E-16 | 2.018160E-20 | -8.649141E-20 | -7.850409E-17 | 8.196680E-20 |
| x^8 y^0 | -4.386339E-25 | -2.258072E-20 | -1.771219E-23 | 2.598018E-24 | 7.374631E-24 | 1.521189E-23 | 1.079160E-19 | -9.602975E-23 |
| x^6 y^2 | -4.827488E-24 | -3.618285E-19 | 4.335482E-23 | -4.195161E-22 | 3.453850E-23 | 1.139754E-22 | -2.072698E-19 | -9.361860E-23 |
| x^4 y^4 | 1.996777E-23 | -1.376532E-19 | -3.618374E-23 | -9.564583E-22 | 8.911496E-23 | 4.298072E-22 | -3.802550E-19 | -3.220820E-23 |
| x^2 y^6 | -1.277830E-22 | -1.053616E-19 | 5.193798E-22 | 9.629256E-20 | 2.613506E-22 | 6.641406E-22 | -1.622167E-18 | 4.702332E-23 |
| x^0 y^8 | 4.088478E-21 | 2.264094E-19 | 3.391238E-20 | 4.853789E-20 | -1.009910E-22 | -2.479826E-22 | -4.070387E-18 | 1.275171E-22 |
| x^8 y^1 | 1.385594E-27 | -2.715449E-21 | -3.137867E-26 | -4.847077E-26 | 1.655409E-26 | 1.285177E-25 | -3.380921E-22 | 1.015073E-26 |
| x^6 y^3 | 2.493522E-26 | -3.605391E-22 | -1.652213E-25 | -1.192298E-24 | -7.569537E-26 | 2.321273E-25 | -6.582271E-21 | 4.965033E-25 |
| x^4 y^5 | 2.058481E-26 | -3.720723E-22 | -3.430904E-25 | 2.311191E-23 | 1.928567E-25 | 1.157227E-24 | -7.415169E-21 | 6.090098E-25 |
| x^2 y^7 | -6.623554E-25 | -5.519968E-22 | 8.046350E-24 | -3.136084E-22 | 5.009656E-26 | -2.319255E-24 | 2.071928E-20 | 1.013341E-24 |
| x^0 y^9 | -1.555231E-24 | -6.665594E-23 | 9.633676E-23 | 6.256923E-22 | -5.513967E-25 | 9.484650E-26 | -3.229963E-20 | 1.109452E-25 |
| x^10 y^0 | 7.263603E-31 | -5.263220E-23 | -5.818590E-29 | -4.991244E-29 | -2.083510E-29 | -5.612184E-29 | 9.141393E-26 | -1.807036E-28 |
| x^8 y^2 | 9.636178E-29 | 3.035165E-23 | 7.493225E-30 | 1.405177E-28 | -1.407282E-28 | 1.094631E-28 | 6.309380E-24 | -4.198491E-28 |
| x^6 y^4 | -5.555475E-29 | 6.115627E-23 | 5.651744E-28 | 7.863113E-27 | -8.218663E-29 | 8.415821E-28 | -3.065420E-24 | -2.429069E-28 |
| x^4 y^6 | -5.309786E-28 | 1.650235E-23 | 8.049875E-27 | -2.609723E-25 | 1.926277E-28 | -3.122552E-27 | 2.078742E-23 | 7.104489E-28 |
| x^2 y^8 | 4.790212E-27 | 5.380691E-24 | 5.032967E-26 | 7.787134E-27 | -1.788464E-27 | -2.068239E-26 | 2.239132E-22 | 5.203767E-28 |
| x^0 y^10 | -6.945393E-26 | -7.323133E-24 | 2.894713E-25 | 1.901163E-23 | 1.403565E-28 | 8.425745E-27 | -9.340445E-24 | 2.736324E-28 |
| x^10 y^1 | -7.752085E-33 | 1.860870E-25 | -9.495456E-32 | -4.358818E-32 | -1.323173E-31 | -6.740977E-31 | -4.091728E-27 | -6.415743E-33 |
| x^8 y^3 | -1.993950E-31 | 9.655863E-27 | -5.672307E-31 | 3.762212E-30 | -3.053195E-31 | 4.997772E-31 | 7.326703E-26 | 7.380451E-31 |
| x^6 y^5 | -4.997322E-31 | 1.481629E-26 | 1.690515E-30 | 8.065937E-30 | 3.547681E-31 | 1.711467E-30 | 2.859895E-25 | 2.492697E-30 |
| x^4 y^7 | -4.229867E-31 | 9.610638E-27 | 3.890811E-31 | 6.457302E-28 | 8.462125E-32 | -2.786566E-29 | 3.880058E-25 | 4.585103E-30 |
| x^2 y^9 | 8.690378E-30 | 1.191730E-26 | -1.252744E-30 | -4.007407E-28 | -2.956009E-30 | -1.957499E-29 | -6.738107E-25 | 1.858734E-30 |
| x^0 y^11 | 4.615795E-30 | 1.722412E-28 | 1.117905E-27 | -1.184473E-25 | 3.853633E-30 | 2.229539E-29 | 1.040916E-24 | 1.610411E-31 |
| x^12 y^0 | -4.021731E-36 | 3.096219E-27 | -8.527993E-35 | 7.076241E-35 | -7.404580E-36 | -5.190574E-35 | 1.350182E-29 | 8.691297E-35 |
| x^10 y^2 | -5.963349E-34 | -1.493750E-28 | 2.432723E-34 | 7.288117E-34 | -1.103698E-34 | -1.180351E-33 | 7.827286E-29 | -1.425856E-33 |
| x^8 y^4 | -1.075365E-33 | -4.809833E-27 | -1.456889E-33 | -1.001072E-32 | -4.429141E-34 | 3.427515E-34 | 9.123858E-28 | -3.423612E-33 |
| x^6 y^6 | 1.821035E-33 | -2.714383E-27 | -1.511377E-32 | 1.443987E-31 | 1.764489E-33 | 9.196823E-33 | 2.438960E-27 | 4.074095E-34 |
| x^4 y^8 | 4.271464E-34 | -5.249202E-28 | -1.955105E-31 | 2.495559E-30 | -2.220577E-33 | -7.374252E-32 | 1.786993E-27 | 1.421077E-33 |
| x^2 y^10 | -6.413768E-32 | -1.141264E-28 | -2.044019E-31 | 3.883935E-30 | 2.524720E-33 | 8.784391E-32 | -1.037026E-26 | 2.742510E-33 |
| x^0 y^12 | 4.542690E-31 | 9.273163E-29 | 2.135094E-30 | 2.003945E-28 | 3.706893E-33 | -1.331022E-32 | 5.015549E-27 | -6.730306E-35 |
| x^12 y^1 | 0 | 0 | 0 | 0 | 0 | 0 | -3.277913E-31 | -9.420567E-38 |
| x^10 y^3 | 0 | 0 | 0 | 0 | 0 | 0 | -1.398932E-30 | -9.695651E-37 |
| x^8 y^5 | 0 | 0 | 0 | 0 | 0 | 0 | 7.052556E-31 | 7.796373E-37 |
| x^6 y^7 | 0 | 0 | 0 | 0 | 0 | 0 | 3.732463E-30 | 6.625532E-36 |
| x^4 y^9 | 0 | 0 | 0 | 0 | 0 | 0 | 4.093155E-30 | 4.445691E-37 |
| x^2 y^11 | 0 | 0 | 0 | 0 | 0 | 0 | -2.131504E-29 | -6.517745E-36 |
| x^0 y^13 | 0 | 0 | 0 | 0 | 0 | 0 | 8.296279E-30 | -2.103472E-37 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -190.635408 | -2.137754 | 0 | 0 | decenter first |
| 3 | 0 | 190.635408 | 2.137754 | 0 | 0 | tilts first |
| 4 | 0 | -455.013891 | -1.312861 | 0 | 0 | decenter first |
| 6 | 0 | 455.013891 | 1.312861 | 0 | 0 | tilts first |
| 7 | 0 | -651.077344 | -2.224551 | 0 | 0 | decenter first |
| 9 | 0 | 651.077344 | 2.224551 | 0 | 0 | tilts first |
| 10 | 0 | -963.557055 | -4.087406 | 0 | 0 | decenter first |
| 12 | 0 | 963.557055 | 4.087406 | 0 | 0 | tilts first |
| 13 | 0 | -1064.104617 | -5.497196 | 0 | 0 | decenter first |
| 15 | 0 | 1064.104617 | 5.497196 | 0 | 0 | tilts first |
| 16 | 0 | -1452.194253 | -0.945767 | 0 | 0 | decenter first |
| 18 | 0 | 1452.194253 | 0.945767 | 0 | 0 | tilts first |
| 19 | 0 | -1832.207819 | 13.063888 | 0 | 0 | decenter first |
| 21 | 0 | 1832.207819 | -13.063888 | 0 | 0 | tilts first |
| 22 | 0 | -1717.753358 | 6.521896 | 0 | 0 | decenter first |
| 24 | 0 | 1717.753358 | -6.521896 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.0005 | printed | text |
| na | numerical aperture at the wafer |  | 0.6 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.1 | printed | text |

## Printed but not compared

- The largest angles of incidence on the mirrors, and the errors of the wavefront and of the
  distortion: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.2 um (rms) in the whole field. The magnification comes out as 1/8.0000 in x and 1/8.0000
  in y, and the angle of the middle ray at the mask as 6.036 deg.
- The first check without the turn of the z axis gave no picture. With it, the picture is sharp down
  to a fraction of a wavelength of visible light, so the reading is certain.
- The middle ray meets every mirror close to its vertex, within 0.23 mm. That tests the places and
  tilts of all mirrors.
- The table gives the y distance of the image plane as 0. The picture of the middle of the mask lies
  at y = -1717.522 on the wafer, nearly in line with mirror 8. The image is a plane, so its own y
  does not matter.
