# Projection optics for lithography with ultraviolet light of 193 nm, 6 freeform mirrors, 8x, NA 0.7

- lens: US9298100B2/figure-12
- source: US9298100B2
- example: FIG. 12, tables 7 and 8
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.7
- magnification: 0.125
- wavelength_um: 0.193
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, eight times smaller, with ultraviolet light of
193 nm. By Carl Zeiss SMT, from the patent "Imaging optical system". The mirrors are XY polynomials
up to order 9, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -1.837 of mirror 1
  is a tilt about x of +1.837 here, and so on.

## System

- Object at a distance of 1022.710 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 109.78), (52, 109.78), (0, 105.78), (0, 113.78).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -6.03 deg.
- Stop: the patent puts it at mirror 2, surface 5. Its size is not given.
- Wavelengths: 0.193 um. The main one is 0.193 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -7390.359 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -822.710 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 513.847 | 0 | mirror | mirror 2, stop here |
| 6 | coordinate break |  | 942.710 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 501.145 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -842.710 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 843.206 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1380.024 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 578.181 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -417.314 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 496.039 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 437.290 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 3.481687E+02 | -9.241869E-01 | -7.566344E-01 | -5.019615E-01 | 1.965937E+01 | 1.267270E-01 |
| x^2 y^0 | 6.555377E-04 | -5.511453E-04 | 2.158158E-04 | -1.699472E-04 | 2.894217E-04 | 5.126962E-06 |
| x^0 y^2 | 3.295088E-05 | -8.776483E-04 | -9.084036E-04 | -2.883162E-04 | 3.472889E-04 | 1.671956E-05 |
| x^2 y^1 | -4.245568E-07 | 3.113324E-08 | 7.395458E-07 | 7.821775E-08 | -4.476295E-07 | -6.764774E-09 |
| x^0 y^3 | 1.390824E-08 | -1.918862E-07 | 8.435308E-08 | -2.628080E-08 | 5.451515E-08 | -2.659596E-09 |
| x^4 y^0 | -3.307013E-10 | -1.191040E-11 | 3.063977E-09 | -3.668514E-11 | 5.377968E-09 | 8.032524E-12 |
| x^2 y^2 | 3.290269E-09 | -6.921528E-11 | 1.233667E-11 | 1.187534E-10 | 2.249411E-08 | 2.023497E-11 |
| x^0 y^4 | -1.463471E-10 | 5.786874E-11 | -6.021292E-12 | -1.106757E-10 | 7.037151E-09 | -5.631157E-12 |
| x^4 y^1 | 2.736617E-12 | 4.032934E-15 | -6.984058E-13 | -8.039415E-14 | -1.260298E-12 | -5.006977E-15 |
| x^2 y^3 | 3.522297E-13 | -1.166725E-13 | -2.454747E-12 | 5.957814E-13 | -1.250078E-11 | -5.698119E-15 |
| x^0 y^5 | -2.490692E-13 | 2.590308E-12 | -3.745572E-13 | -1.408338E-14 | -2.442407E-11 | -7.179108E-15 |
| x^6 y^0 | -1.862455E-14 | 6.281324E-18 | -2.148629E-14 | -6.004672E-17 | 1.997946E-13 | -1.011352E-17 |
| x^4 y^2 | -7.981936E-14 | 4.496399E-17 | -1.242837E-14 | -6.611499E-16 | 2.590470E-13 | -6.909855E-17 |
| x^2 y^4 | -4.901925E-14 | -3.029567E-16 | -3.758114E-15 | 9.515240E-16 | -2.673556E-13 | -1.224111E-16 |
| x^0 y^6 | 2.434885E-16 | 1.266995E-14 | 1.367511E-16 | 6.466128E-17 | 2.511816E-13 | -4.838450E-17 |
| x^6 y^1 | 2.013361E-16 | 1.162633E-19 | 1.149857E-17 | -3.125791E-19 | -1.332065E-15 | -1.469592E-20 |
| x^4 y^3 | 3.552832E-16 | 1.010087E-18 | -1.441396E-16 | -1.842092E-18 | -2.995433E-15 | -1.117419E-19 |
| x^2 y^5 | -9.924040E-19 | -2.022287E-19 | -1.400280E-17 | 1.100935E-18 | -2.362122E-15 | -1.093754E-19 |
| x^0 y^7 | 1.950700E-18 | -1.249257E-17 | 6.126115E-19 | 3.018212E-20 | 2.029387E-15 | -2.279935E-20 |
| x^8 y^0 | -1.816371E-19 | 8.241847E-23 | 1.607901E-19 | -2.596493E-23 | 6.322415E-18 | -1.205865E-22 |
| x^6 y^2 | -1.231881E-18 | 1.602604E-21 | 2.552251E-19 | -7.939427E-22 | 1.136621E-17 | -2.391492E-22 |
| x^4 y^4 | -1.457234E-19 | 1.343999E-20 | -6.277420E-19 | -2.461049E-21 | -7.995361E-19 | -1.719723E-22 |
| x^2 y^6 | 5.627869E-19 | 1.086725E-20 | 2.371593E-20 | 9.514060E-22 | -3.361939E-17 | -2.245468E-22 |
| x^0 y^8 | 3.626451E-21 | -2.072810E-20 | -3.369745E-21 | -6.523915E-23 | -4.042492E-18 | -1.070962E-22 |
| x^8 y^1 | 1.644403E-21 | 5.521298E-25 | 7.387878E-22 | -4.934005E-26 | -4.739358E-20 | 1.327526E-25 |
| x^6 y^3 | 2.012939E-21 | 1.839641E-23 | 6.948031E-22 | -5.010250E-25 | -3.213699E-19 | 8.788103E-25 |
| x^4 y^5 | -9.196304E-22 | 1.613032E-22 | -7.384331E-22 | -1.017620E-24 | -4.869993E-19 | 1.435145E-24 |
| x^2 y^7 | -8.444082E-22 | 4.724249E-22 | 1.160142E-22 | 5.807469E-25 | -3.565433E-19 | 5.071171E-25 |
| x^0 y^9 | -1.391751E-24 | -1.535204E-22 | -1.540508E-24 | 3.217510E-27 | -5.879640E-20 | -1.515906E-26 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -197.752 | 1.837 | 0 | 0 | decenter first |
| 3 | 0 | 197.752 | -1.837 | 0 | 0 | tilts first |
| 4 | 0 | -67.646 | 3.960 | 0 | 0 | decenter first |
| 6 | 0 | 67.646 | -3.960 | 0 | 0 | tilts first |
| 7 | 0 | -76.378 | 2.990 | 0 | 0 | decenter first |
| 9 | 0 | 76.378 | -2.990 | 0 | 0 | tilts first |
| 10 | 0 | -20.289 | 9.847 | 0 | 0 | decenter first |
| 12 | 0 | 20.289 | -9.847 | 0 | 0 | tilts first |
| 13 | 0 | -432.652 | 0.659 | 0 | 0 | decenter first |
| 15 | 0 | 432.652 | -0.659 | 0 | 0 | tilts first |
| 16 | 0 | -422.877 | 1.856 | 0 | 0 | decenter first |
| 18 | 0 | 422.877 | -1.856 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 549 | mm | 1.65 | printed | text |
| len | distance between mask and wafer | along z | 1700 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 7.2 um (rms) in the middle of the field, and within 7.2 um at its edges and corners. At the
  wafer that is 0.9 um and 0.9 um. The magnification comes out as 1/8.000 in x and 1/7.996 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
