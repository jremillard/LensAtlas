# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.6

- lens: US9298100B2/figure-14
- source: US9298100B2
- example: FIG. 14, tables 9 and 10
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.6
- magnification: 0.125
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, eight times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system". The mirrors are XY polynomials
up to order 10, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the
light, so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors, so it
  changes nothing.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -3.803 of mirror 1
  is a tilt about x of +3.803 here, and so on.

## System

- Object at a distance of 423.049 from surface 1.
- Numerical aperture at the object 0.075.
- Fields, object height in mm as (x, y): (0, 103.98), (52, 103.98), (0, 99.98), (0, 107.98).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 5.9 deg.
- Stop: the patent puts it at mirror 3, surface 8. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 291.429 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -320.693 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 682.291 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 698.472 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 327.553 | 0 | mirror | mirror 3, stop here |
| 9 | coordinate break |  | -250.085 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 398.721 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 909.257 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 1753.638 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -620.641 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 834.258 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 660.641 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -9.797768E-01 | -2.654407E-01 | 3.633187E+00 | -2.607926E-01 | 3.367484E+01 | 3.003345E-01 |
| x^2 y^0 | -6.757907E-04 | -9.897313E-05 | -6.055737E-04 | -1.712326E-04 | 8.316524E-06 | 3.449849E-05 |
| x^0 y^2 | -6.711750E-04 | -1.286106E-04 | -5.464279E-04 | -1.127817E-04 | 1.666997E-06 | 3.303139E-05 |
| x^2 y^1 | -1.718471E-07 | 8.106102E-09 | 3.559721E-08 | -1.625547E-07 | -3.433987E-08 | -5.594447E-10 |
| x^0 y^3 | 8.441316E-08 | 2.066449E-08 | 2.993241E-07 | -2.438542E-07 | -5.340235E-09 | 2.648587E-10 |
| x^4 y^0 | -4.235340E-10 | -6.184068E-11 | -1.590557E-08 | -5.148175E-11 | 9.293663E-10 | 1.431375E-12 |
| x^2 y^2 | -2.833593E-10 | -1.232739E-10 | -2.294580E-08 | 6.076202E-11 | 1.884838E-09 | 4.501941E-12 |
| x^0 y^4 | -6.283000E-09 | -1.538541E-11 | -7.807703E-09 | 4.592939E-10 | 9.735975E-10 | 3.169895E-12 |
| x^4 y^1 | 5.216941E-13 | 1.355055E-14 | -4.125213E-11 | -5.236068E-13 | -6.108177E-14 | 4.760532E-16 |
| x^2 y^3 | -5.462082E-12 | 1.539145E-13 | 5.882108E-11 | -7.857103E-13 | 5.606699E-14 | -1.383433E-15 |
| x^0 y^5 | 3.841515E-11 | -4.826907E-15 | 6.536341E-11 | -1.173929E-12 | 6.122980E-14 | -1.198686E-15 |
| x^6 y^0 | -2.961655E-14 | -5.649609E-16 | -5.319482E-13 | 1.037860E-15 | 1.575126E-15 | 5.280799E-19 |
| x^4 y^2 | -6.986732E-15 | 1.523728E-17 | -1.125923E-12 | 4.138161E-15 | 5.066143E-15 | 3.110524E-18 |
| x^2 y^4 | 5.755669E-14 | -1.992110E-16 | -9.962349E-13 | -5.642387E-15 | 5.364157E-15 | 3.810873E-18 |
| x^0 y^6 | -7.476803E-14 | -3.652597E-17 | -1.721064E-13 | -2.311791E-16 | 1.498586E-15 | 9.716738E-19 |
| x^6 y^1 | 8.136042E-16 | 1.347989E-18 | 1.560712E-15 | -3.431381E-17 | 1.006276E-18 | -1.255738E-22 |
| x^4 y^3 | 1.102636E-17 | 9.697709E-22 | 2.841374E-15 | -6.361244E-17 | -5.733345E-19 | -1.261922E-21 |
| x^2 y^5 | 1.331907E-16 | -1.331590E-20 | 2.163234E-15 | 2.657780E-17 | -1.545019E-18 | -3.386914E-22 |
| x^0 y^7 | 3.093492E-17 | 0 | 2.304330E-15 | 1.049058E-19 | 3.738255E-20 | 1.710371E-22 |
| x^8 y^0 | 1.506508E-18 | 5.810497E-21 | 1.133674E-17 | 6.127110E-21 | 3.186325E-21 | 1.107455E-24 |
| x^6 y^2 | -1.013674E-17 | 6.179938E-22 | -5.629342E-17 | 3.657501E-19 | 2.411205E-20 | 2.133982E-24 |
| x^4 y^4 | -1.366007E-18 | -3.261229E-22 | -8.750490E-17 | 4.374764E-19 | 3.931624E-20 | 4.739463E-24 |
| x^2 y^6 | -1.047171E-18 | -1.345299E-22 | -1.260161E-17 | -6.674633E-20 | 2.052091E-20 | 3.396921E-24 |
| x^0 y^8 | -9.482484E-19 | -7.567828E-23 | -3.447928E-18 | -3.054349E-21 | 6.173346E-21 | 9.678311E-25 |
| x^8 y^1 | -5.877725E-20 | -1.822355E-23 | -4.253705E-19 | -1.365311E-22 | -1.472429E-23 | 2.361551E-27 |
| x^6 y^3 | 4.790823E-20 | -3.116535E-24 | -6.154610E-19 | -1.894833E-21 | -3.675978E-23 | 1.990878E-27 |
| x^4 y^5 | 8.584886E-21 | -9.980946E-26 | 2.375768E-19 | -1.854722E-21 | -2.816555E-23 | -4.075851E-27 |
| x^2 y^7 | -1.694967E-20 | -4.093120E-26 | 7.589434E-19 | -4.379199E-23 | -6.563563E-24 | -5.800819E-27 |
| x^0 y^9 | 2.326792E-21 | 0 | 1.307119E-19 | -2.515286E-23 | 2.606727E-24 | -1.858737E-28 |
| x^10 y^0 | 1.401272E-22 | 6.373969E-27 | 2.615474E-22 | 2.577682E-25 | 4.145747E-26 | -1.274796E-31 |
| x^8 y^2 | 3.458862E-22 | 1.154175E-26 | -7.752079E-21 | 5.165996E-25 | 1.524801E-25 | -2.154682E-30 |
| x^6 y^4 | -6.486950E-23 | -8.465791E-29 | -1.437881E-20 | 3.499212E-24 | 2.916563E-25 | 4.867171E-30 |
| x^4 y^6 | -2.005656E-23 | -2.584491E-28 | -1.352099E-21 | 3.142335E-24 | 3.587746E-25 | 1.828109E-29 |
| x^2 y^8 | 6.434247E-23 | -5.536465E-29 | 7.452494E-21 | 3.871445E-25 | 2.307038E-25 | 1.576792E-29 |
| x^0 y^10 | 1.692634E-24 | 0 | 1.578385E-21 | 1.350146E-25 | 2.372597E-26 | 1.664967E-30 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 72.424 | 3.803 | 0 | 0 | decenter first |
| 3 | 0 | -72.424 | -3.803 | 0 | 0 | tilts first |
| 4 | 0 | -276.725 | -24.855 | 0 | 0 | decenter first |
| 6 | 0 | 276.725 | 24.855 | 0 | 0 | tilts first |
| 7 | 0 | 184.767 | -1.633 | 0 | 0 | decenter first |
| 9 | 0 | -184.767 | 1.633 | 0 | 0 | tilts first |
| 10 | 0 | -26.657 | -24.917 | 0 | 0 | decenter first |
| 12 | 0 | 26.657 | 24.917 | 0 | 0 | tilts first |
| 13 | 0 | 97.145 | -0.012 | 0 | 0 | decenter first |
| 15 | 0 | -97.145 | 0.012 | 0 | 0 | tilts first |
| 16 | 0 | 97.828 | 0.062 | 0 | 0 | decenter first |
| 18 | 0 | -97.828 | -0.062 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.6 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 7.07 | mm | 0.5 | printed | text |
| len | distance between mask and wafer | along z | 1500 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 5.9 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 2.6 um (rms) in the middle of the field, and within 2.6 um at its edges and corners. At the
  wafer that is 0.33 um and 0.33 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- A ray can meet the formula of mirror 2 more than once. A program that starts its search far from
  the mirror may take the wrong crossing for the rays at the edge. The right one lies within 700 mm
  of the vertex, where the root of the conic exists.
