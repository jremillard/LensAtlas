# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.35, with intermediate image

- lens: US9304408B2/figure-5
- source: US9304408B2
- example: FIG. 5, the last three tables of the patent
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.35
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Projection objective for microlithography". The mirrors
are XY polynomials up to order 10, symmetric in x, and each is shifted and tilted. There is one
picture in between, unlike in the other three designs of this patent.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" 0.326 of mirror 1 is
  a tilt about x of -0.326 here, and so on.

## System

- Object at a distance of 727.645 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 111.02), (52, 111.02), (0, 107.02), (0, 115.02). The
  place and the size of the field are not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -5.94 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -1521.368 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -420.551 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 4501.739 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 540.503 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 501.375 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -313.416 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 629.382 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 868.085 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 394.891 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -430.827 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 527.648 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 501.480 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -6.934683E+00 | -1.133415E+02 | -4.491203E+00 | 2.864941E-01 | 6.830961E+00 | 8.266681E-02 |
| x^2 y^0 | -1.784786E-04 | -1.625398E-04 | -4.091759E-04 | -1.283213E-05 | 1.852188E-04 | 1.527974E-06 |
| x^0 y^2 | -1.924874E-04 | -2.007476E-04 | -4.089273E-04 | -3.385713E-05 | 1.462618E-04 | 1.999354E-06 |
| x^2 y^1 | 7.567253E-08 | 3.033726E-07 | 4.563127E-07 | 3.550829E-08 | 2.779793E-07 | 6.063643E-10 |
| x^0 y^3 | 4.318244E-08 | 4.548440E-09 | -4.162578E-08 | -2.113434E-08 | 6.705950E-07 | 5.861708E-09 |
| x^4 y^0 | -4.430972E-10 | -1.014203E-09 | 4.055457E-09 | -6.220378E-11 | -8.891669E-10 | -1.395997E-11 |
| x^2 y^2 | -8.520546E-10 | -6.881264E-10 | 8.939911E-09 | -1.392199E-10 | 5.141975E-09 | -1.167067E-11 |
| x^0 y^4 | -4.543477E-10 | 9.382921E-10 | 5.474325E-09 | -6.995794E-11 | 5.400196E-10 | 3.206239E-12 |
| x^4 y^1 | -2.099305E-14 | -4.394241E-13 | -5.095787E-12 | -1.116149E-14 | -3.574353E-13 | 5.504390E-15 |
| x^2 y^3 | -9.594625E-14 | -5.563377E-12 | -2.467721E-12 | 1.007439E-14 | 1.351005E-11 | 1.988648E-14 |
| x^0 y^5 | -6.552756E-13 | -1.586808E-11 | 3.433129E-11 | 1.283373E-12 | 5.833169E-11 | 8.273816E-15 |
| x^6 y^0 | -5.518407E-17 | -4.175604E-15 | -2.733992E-14 | -9.578075E-17 | -7.907746E-14 | -2.844119E-17 |
| x^4 y^2 | 1.982470E-16 | 5.202976E-15 | -3.722675E-14 | 1.225726E-16 | 2.278266E-14 | -2.154623E-17 |
| x^2 y^4 | 3.530434E-16 | 2.469563E-14 | -2.047537E-13 | -1.207944E-15 | 2.530016E-13 | 2.350448E-18 |
| x^0 y^6 | 1.142642E-15 | 2.708016E-14 | -7.131019E-34 | 1.880641E-14 | 1.622798E-13 | -9.962638E-18 |
| x^6 y^1 | -6.790512E-20 | -1.328271E-17 | -2.926272E-16 | -2.248097E-19 | -4.457988E-16 | 8.532237E-21 |
| x^4 y^3 | -6.322471E-19 | 3.908456E-17 | -2.737455E-16 | -7.629602E-20 | 1.416184E-15 | 3.243375E-20 |
| x^2 y^5 | -1.195858E-17 | -5.908420E-17 | 6.146576E-15 | 1.102606E-16 | 3.414825E-15 | -2.740056E-21 |
| x^0 y^7 | 2.350101E-17 | -1.477424E-15 | 5.232866E-14 | 1.218965E-15 | 1.819850E-15 | -1.903739E-19 |
| x^8 y^0 | -6.917298E-22 | 8.248359E-20 | 6.770710E-19 | 9.667078E-22 | -3.953231E-39 | -4.407667E-23 |
| x^6 y^2 | -4.633739E-22 | 1.268409E-19 | -1.035701E-18 | -6.006155E-20 | 2.725218E-38 | -6.933821E-23 |
| x^4 y^4 | -1.497254E-20 | -1.719209E-18 | -3.217683E-18 | -1.742201E-20 | -1.679944E-39 | 4.964397E-23 |
| x^2 y^6 | -3.969941E-20 | -3.497307E-18 | 4.228227E-17 | -2.656234E-18 | 4.611895E-18 | 1.663632E-22 |
| x^0 y^8 | 6.708554E-20 | 1.187270E-18 | 2.685040E-38 | -1.611964E-39 | 4.730942E-18 | 6.011162E-23 |
| x^8 y^1 | -4.466562E-24 | 3.597751E-23 | 2.879249E-20 | -1.588496E-23 | -5.662885E-20 | 5.805689E-26 |
| x^6 y^3 | 2.874487E-23 | 1.003878E-20 | 6.793162E-20 | 3.438183E-23 | -1.071225E-20 | -1.310631E-25 |
| x^4 y^5 | 2.249612E-23 | 1.390470E-20 | 1.950655E-19 | 1.008316E-21 | -6.062162E-20 | -3.380438E-25 |
| x^2 y^7 | 5.258895E-22 | 2.194560E-20 | -2.724912E-18 | -3.405763E-20 | -1.780372E-19 | 1.649113E-25 |
| x^0 y^9 | -4.497858E-21 | 2.311634E-19 | -2.656603E-17 | -3.124398E-19 | -1.417439E-19 | 2.296226E-24 |
| x^10 y^0 | 0 | -6.351950E-24 | -8.560053E-23 | -4.339912E-26 | -8.430614E-22 | -3.388610E-28 |
| x^8 y^2 | 0 | 4.523937E-24 | 9.792140E-22 | 2.952972E-24 | 9.614763E-23 | 1.083831E-27 |
| x^6 y^4 | 0 | -9.774541E-23 | -2.428620E-21 | -5.303412E-24 | -1.020095E-22 | 3.199302E-27 |
| x^4 y^6 | 0 | 4.704150E-23 | 1.195308E-42 | 2.279968E-23 | -6.658041E-23 | 1.968405E-27 |
| x^2 y^8 | 0 | 1.270549E-22 | 1.329832E-41 | 8.858543E-22 | 5.185397E-22 | 3.257732E-28 |
| x^0 y^10 | 0 | -1.244299E-21 | -8.254524E-44 | -6.003123E-22 | 5.204197E-23 | 1.473250E-27 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 37.685 | -0.326 | 0 | 0 | decenter first |
| 3 | 0 | -37.685 | 0.326 | 0 | 0 | tilts first |
| 4 | 0 | -15.713 | 3.648 | 0 | 0 | decenter first |
| 6 | 0 | 15.713 | -3.648 | 0 | 0 | tilts first |
| 7 | 0 | -139.004 | 5.539 | 0 | 0 | decenter first |
| 9 | 0 | 139.004 | -5.539 | 0 | 0 | tilts first |
| 10 | 0 | -151.477 | 5.647 | 0 | 0 | decenter first |
| 12 | 0 | 151.477 | -5.647 | 0 | 0 | tilts first |
| 13 | 0 | -395.184 | -4.878 | 0 | 0 | decenter first |
| 15 | 0 | 395.184 | 4.878 | 0 | 0 | tilts first |
| 16 | 0 | -440.921 | -5.248 | 0 | 0 | decenter first |
| 18 | 0 | 440.921 | 5.248 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.35 |  | 0.004 | printed | text |

## Printed but not compared

- The angles of incidence on mirror 5, 0.15 to 23.72 deg. The length of 1500 mm and the shift
  between the fields of 580 mm: the tables give 1472.9 and about 555 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 1.2 um (rms) in the middle of the field, and within 1.4 um at its edges and corners. At the
  wafer that is 0.29 um and 0.34 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp from y = -445 to -440 at the
  wafer, and gets worse quickly on both sides.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
