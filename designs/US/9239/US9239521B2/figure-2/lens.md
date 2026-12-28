# Projection optics for lithography with ultraviolet light of 193.3 nm, 6 freeform mirrors and 6 lenses, 4x, NA 0.8

- lens: US9239521B2/figure-2
- source: US9239521B2
- example: FIG. 2, the four tables
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: freeform XY polynomial, mirror, tilted and decentered, even asphere
- materials: mirrors, fused silica
- configurations: 1
- object: finite
- numerical_aperture: 0.8
- magnification: -0.25
- object_field_mm: 104 x 24
- wavelength_um: 0.1933
- reading: AI

## Description

Six freeform mirrors followed by six lenses of fused silica that image a mask onto a wafer, four
times smaller, with ultraviolet light of 193.3 nm. By Carl Zeiss SMT, from the patent "Projection
optics for microlithography". The mirrors are XY polynomials up to order 10, symmetric in x, and
each is shifted and tilted. Each lens has one aspheric face. There are two pictures in between. Both
the mirrors and the lenses must be right for a sharp picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- The material column gives the index at 193.3 nm.
- Surface of the mirrors: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times
  x^i y^j. The patent prints X2Y3 for x^2 y^3.
- Conic and asphere of the lenses: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c
  = 1/radius and r is the distance from the axis. K = 0 is a sphere. The patent calls A4 to A12 A to
  E.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" 29.034 of mirror 1
  is a tilt about x of -29.034 here, and so on.

## System

- Object at a distance of 270.081 from surface 1.
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 0), (52, 0), (0, 12), (0, -12).
- The middle of the light cone at the object is at a right angle to it.
- Stop: surface 21. Its size is not given.
- Wavelengths: 0.1933 um. The main one is 0.1933 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -252.965 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -238.081 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -406.220 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 891.920 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -979.012 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -891.920 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1445.893 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 891.920 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 223.730 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -194.805 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 214.750 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 447.659 |  |  |
| 19 | sphere | 917.582 | 80.000 | 1.560491 | lens 1 |
| 20 | even asphere | -395.946 | 113.054 | air | lens 1 |
| 21 | sphere | infinity | 61.038 | air | stop |
| 22 | even asphere | 728.174 | 80.000 | 1.560491 | lens 2 |
| 23 | sphere | -447.709 | 72.468 | air | lens 2 |
| 24 | even asphere | 1274.086 | 80.000 | 1.560491 | lens 3 |
| 25 | sphere | -344.145 | 16.037 | air | lens 3 |
| 26 | even asphere | 287.238 | 83.816 | 1.560491 | lens 4 |
| 27 | sphere | -560.707 | 2.069 | air | lens 4 |
| 28 | sphere | 291.341 | 59.824 | 1.560491 | lens 5 |
| 29 | even asphere | 584.886 | 15.839 | air | lens 5 |
| 30 | even asphere | 471.437 | 55.444 | 1.560491 | lens 6 |
| 31 | sphere | infinity | 10.001 | air | lens 6 |
| 32 | sphere | infinity |  |  | image, the wafer |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | -5.320892E+00 | 0 | 1.887087E-13 | -2.425975E-18 | 1.942174E-24 | 1.934240E-27 |
| 22 | 0 | -1.988938E-08 | -1.531838E-13 | -1.077221E-18 | -2.420592E-23 | -8.586290E-28 |
| 24 | 0 | -1.463509E-09 | -6.363694E-14 | 4.281797E-19 | -1.251778E-23 | 3.666866E-29 |
| 26 | -4.766092E+00 | 0 | -6.652848E-13 | 2.251669E-17 | -6.275180E-23 | -3.691459E-27 |
| 29 | 0 | -9.475075E-08 | 7.801991E-12 | -3.331273E-16 | 1.114370E-20 | -5.980525E-25 |
| 30 | 0 | -3.645569E-08 | 9.565989E-12 | -9.233817E-16 | 7.314484E-20 | -9.261069E-24 |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -7.021612E-01 | -2.157890E+00 | -7.667374E-01 | -1.806988E+00 | 1.063503E+00 | -1.746422E-01 |
| x^2 y^0 | 9.095147E-04 | 3.668196E-04 | 2.973173E-04 | -4.649230E-05 | -1.183376E-03 | -3.419562E-04 |
| x^0 y^2 | 6.389416E-04 | 2.560392E-04 | 2.978561E-04 | -7.671144E-05 | -9.182562E-04 | -3.007775E-04 |
| x^2 y^1 | -8.076564E-07 | -6.252867E-07 | -3.355736E-08 | -6.400021E-08 | 9.454888E-06 | 2.940059E-07 |
| x^0 y^3 | -2.117970E-06 | -5.447745E-07 | -2.754244E-08 | -1.460071E-08 | 6.613284E-07 | 1.847585E-07 |
| x^4 y^0 | -2.138970E-10 | -8.640102E-09 | 3.920489E-11 | 8.751552E-11 | -4.472091E-08 | -1.426177E-09 |
| x^2 y^2 | -6.007701E-09 | -2.165820E-08 | 6.203578E-11 | 3.851618E-11 | 1.500646E-07 | -1.613361E-09 |
| x^0 y^4 | -9.250730E-09 | -6.779145E-09 | 6.568625E-11 | 1.229035E-10 | -1.127945E-07 | -1.408353E-09 |
| x^4 y^1 | -2.056552E-11 | -8.895852E-12 | -1.220037E-14 | 2.660699E-13 | -2.255937E-09 | 4.795621E-12 |
| x^2 y^3 | -4.739414E-11 | 5.099086E-12 | -6.214499E-14 | -8.442145E-15 | 3.342074E-09 | 7.024093E-12 |
| x^0 y^5 | -3.327059E-11 | 2.955670E-11 | 7.082062E-14 | 8.855762E-14 | -1.023558E-09 | -2.144019E-13 |
| x^6 y^0 | -1.832168E-14 | -1.470440E-13 | -5.507976E-18 | -3.219684E-17 | -1.402903E-11 | -2.945400E-15 |
| x^4 y^2 | -1.922635E-13 | -1.214485E-12 | 9.317572E-17 | 5.849016E-16 | -7.112824E-11 | -4.171618E-15 |
| x^2 y^4 | -1.575366E-13 | -3.577373E-14 | 2.207096E-16 | -7.153565E-17 | 3.488042E-11 | -2.806538E-14 |
| x^0 y^6 | -8.968203E-14 | 7.845522E-13 | 7.803209E-17 | 2.198865E-17 | 3.795039E-12 | -3.038365E-14 |
| x^6 y^1 | -1.281116E-16 | -2.627145E-15 | -4.849826E-20 | -9.242214E-20 | -4.829253E-13 | 1.984066E-16 |
| x^4 y^3 | -9.140726E-16 | -3.557075E-15 | 3.159899E-19 | 6.234055E-19 | -1.008249E-12 | 4.813599E-16 |
| x^2 y^5 | -2.413169E-16 | 1.757810E-15 | 9.795658E-19 | -2.688674E-19 | 1.917495E-13 | 3.980208E-16 |
| x^0 y^7 | -3.754943E-16 | 5.872039E-15 | -9.221194E-20 | -7.819713E-21 | 1.901940E-13 | 3.896110E-17 |
| x^8 y^0 | 5.695077E-20 | 7.943905E-18 | -5.452381E-23 | -1.225852E-22 | 3.587655E-15 | -4.740965E-19 |
| x^6 y^2 | -1.254319E-18 | 2.689048E-16 | -1.335406E-22 | -3.678195E-23 | -7.156201E-15 | -7.811848E-19 |
| x^4 y^4 | -1.658577E-18 | 3.240175E-16 | 4.953597E-22 | 4.109732E-22 | -6.930341E-15 | 6.890495E-19 |
| x^2 y^6 | 4.989886E-20 | 1.087723E-17 | 1.704149E-21 | -2.812559E-22 | -3.664911E-16 | 2.629890E-19 |
| x^0 y^8 | -1.551184E-18 | 2.695661E-17 | -3.595780E-22 | 2.753738E-23 | 1.738454E-15 | 5.135593E-20 |
| x^8 y^1 | -9.973638E-21 | 1.930861E-18 | -1.667244E-25 | -2.536190E-25 | 9.857871E-17 | -1.714248E-21 |
| x^6 y^3 | -7.606565E-21 | 6.217397E-18 | -2.273189E-25 | 1.022753E-25 | -6.200635E-17 | -6.960381E-21 |
| x^4 y^5 | 4.843747E-22 | 4.566777E-18 | 2.515461E-25 | 2.188836E-25 | -1.792880E-17 | -9.623084E-21 |
| x^2 y^7 | 1.828007E-23 | -1.014580E-19 | 1.345882E-24 | -1.041776E-25 | -9.929708E-18 | -5.083648E-21 |
| x^0 y^9 | -3.672869E-21 | 3.548978E-20 | -3.911346E-25 | 3.732796E-26 | 6.950217E-18 | 1.389683E-21 |
| x^10 y^0 | -2.139041E-23 | 3.593455E-21 | -1.343515E-29 | -1.288642E-29 | 3.181161E-19 | 1.291645E-23 |
| x^8 y^2 | -4.164394E-23 | 1.984011E-20 | -1.655578E-28 | -1.291875E-28 | 4.620193E-19 | 8.021568E-23 |
| x^6 y^4 | -1.391966E-23 | 3.356495E-20 | -1.667437E-28 | 9.320319E-29 | -2.306996E-19 | 1.145367E-22 |
| x^4 y^6 | 2.959150E-24 | 1.871129E-20 | 4.168020E-30 | 8.701089E-29 | -9.628058E-21 | -2.791674E-23 |
| x^2 y^8 | -1.066355E-24 | 2.488743E-22 | 4.086345E-28 | 3.310765E-31 | -4.149211E-20 | -9.425279E-23 |
| x^0 y^10 | -3.494516E-24 | 1.039002E-22 | -1.471588E-28 | 1.304435E-29 | 9.112470E-21 | -4.264041E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 163.446 | -29.034 | 0 | 0 | decenter first |
| 3 | 0 | -163.446 | 29.034 | 0 | 0 | tilts first |
| 4 | 0 | -22.380 | 0.370 | 0 | 0 | decenter first |
| 6 | 0 | 22.380 | -0.370 | 0 | 0 | tilts first |
| 7 | 0 | -119.285 | -3.988 | 0 | 0 | decenter first |
| 9 | 0 | 119.285 | 3.988 | 0 | 0 | tilts first |
| 10 | 0 | 124.459 | -1.234 | 0 | 0 | decenter first |
| 12 | 0 | -124.459 | 1.234 | 0 | 0 | tilts first |
| 13 | 0 | 36.347 | -7.717 | 0 | 0 | decenter first |
| 15 | 0 | -36.347 | 7.717 | 0 | 0 | tilts first |
| 16 | 0 | -37.190 | -3.171 | 0 | 0 | decenter first |
| 18 | 0 | 37.190 | 3.171 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | -0.25 |  | 0.0005 | printed | text, demagnifies by a factor of 4 |
| na | numerical aperture at the image |  | 0.8 |  | 0.003 | printed | text |

## Printed but not compared

- The error of the wavefront, at most 0.08 wavelengths, and the distortion, about 25 nm: only as
  text and maps in figures 3 and 4. The index at 193.2 and 193.4 nm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays of the full cone meet at the wafer within 0.3 um (rms) in the middle of the field
  and within 0.34 um at its edges and corners. The magnification is -0.2500 in x and -0.2500 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- In the table of the mirrors the label X2 is printed twice. The second one, between Y2 and Y3, is
  X2Y.
- The patent gives three wavelengths, 193.2, 193.3 and 193.4 nm. The laser has a bandwidth of only
  0.3 pm, so the middle one is used here.
