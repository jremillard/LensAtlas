# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-3
- source: US10928720B2
- example: numerical example 3, tables 17 to 21
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, freeform XY polynomial, toroid or cylinder, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- object_field_mm: 9.856 x 6.162
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by Panasonic, from the patent
"Projection optical system, image projection device and image projection system". 17 lenses make a
real image in front of a concave freeform mirror. The mirror enlarges it, and a flat mirror sends
the light through a curved cover plate to the screen. The freeform mirror is an XY polynomial up to
order 10. The picture element lies beside the axis. The size of the picture and its sharpness far
from the axis test every coefficient.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. "infinity" in one of them
  is a cylinder.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 12, diameter 9.702.
- Fields, object height in mm as (x, y): (0, 1.413), (4.928, 1.413), (0, 4.494), (4.928, 4.494), (0,
  7.575), (4.928, 7.575).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 11.000 | air | glass block |
| 4 | even asphere | 19.604 | 6.605 | 1.52501 / 70.33 |  |
| 5 | even asphere | -98.540 | 0.784 | air |  |
| 6 | sphere | 16.726 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 9.998 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -20.060 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 60.865 | 0.442 | air |  |
| 10 | sphere | 30.048 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -156.814 | 16.286 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -185.450 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -41.024 | 28.332 | air |  |
| 15 | sphere | -14.569 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -23.202 | 0.100 | air |  |
| 17 | sphere | 46.141 | 7.286 | 1.69895 / 30.05 |  |
| 18 | sphere | 102.570 | 3.903 | air |  |
| 19 | sphere | 56.952 | 7.994 | 1.74077 / 27.76 |  |
| 20 | sphere | -112.876 | 5.786 | air |  |
| 21 | sphere | -56.037 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -167.258 | 0.531 | air |  |
| 23 | sphere | 28.170 | 13.933 | 1.66672 / 48.30 |  |
| 24 | sphere | 1412.329 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 92.013 | 3.512 | air |  |
| 26 | even asphere | -71.096 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 72.273 | 4.548 | air |  |
| 28 | sphere | -52.927 | 2.073 | 1.92286 / 20.88 |  |
| 29 | sphere | 362.307 | 0.755 | air |  |
| 30 | sphere | -1347.178 | 1.969 | 1.92286 / 20.88 |  |
| 31 | sphere | 67.911 | 8.143 | air |  |
| 32 | sphere | -847.537 | 12.169 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.731 | 2.988 | air |  |
| 34 | even asphere | -63.864 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -39.765 | 0.100 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -52.151 | -44.453 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 6.122 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 396.508 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.14519 | 3.2785E-05 | -4.6577E-08 | -5.8008E-10 | 2.5361E-12 | 1.7417E-14 | -8.1652E-17 | -4.9249E-19 |
| 5 | 0 | 4.8627E-05 | 1.1075E-07 | -2.3931E-09 | 8.7676E-12 | 9.6073E-14 | -1.1087E-15 | 2.6713E-18 |
| 26 | -22.46949 | 2.1599E-05 | -2.2634E-07 | 8.4689E-10 | -1.1479E-12 | 2.6030E-16 | 7.4621E-19 | -4.9764E-22 |
| 27 | 0 | -1.9273E-05 | -9.4041E-08 | 3.9125E-10 | 2.9702E-13 | -2.3441E-15 | 3.0715E-18 | 0 |
| 34 | 3.37302 | -4.3245E-05 | 4.4133E-09 | 7.1786E-11 | 2.1991E-14 | -7.2066E-17 | 5.4511E-21 | 0 |
| 35 | 0.97545 | -2.6546E-05 | -3.8288E-08 | 1.5052E-10 | 8.7575E-14 | -2.8593E-16 | -1.4300E-19 | 3.3685E-22 |

| term | surface 37 |
|---|---|
| K | -0.323129172 |
| x^2 y^0 | -8.32646E-04 |
| x^0 y^2 | 1.95376E-02 |
| x^2 y^1 | 2.15765E-05 |
| x^0 y^3 | -6.14416E-04 |
| x^4 y^0 | 3.96084E-06 |
| x^2 y^2 | -4.00565E-06 |
| x^0 y^4 | 1.42803E-05 |
| x^4 y^1 | -6.53457E-07 |
| x^2 y^3 | 6.92207E-08 |
| x^0 y^5 | -1.50980E-07 |
| x^6 y^0 | -4.73743E-09 |
| x^4 y^2 | 4.33401E-08 |
| x^2 y^4 | -4.11962E-09 |
| x^0 y^6 | 1.75737E-10 |
| x^6 y^1 | 6.31989E-10 |
| x^4 y^3 | -1.56757E-09 |
| x^2 y^5 | 3.98014E-10 |
| x^0 y^7 | 1.11173E-11 |
| x^8 y^0 | 4.40583E-13 |
| x^6 y^2 | -3.17712E-11 |
| x^4 y^4 | 3.16793E-11 |
| x^2 y^6 | -1.66256E-11 |
| x^0 y^8 | -3.23104E-14 |
| x^8 y^1 | -4.39165E-14 |
| x^6 y^3 | 7.37975E-13 |
| x^4 y^5 | -3.31824E-13 |
| x^2 y^7 | 2.95377E-13 |
| x^0 y^9 | 6.30244E-16 |
| x^10 y^0 | 4.65419E-16 |
| x^8 y^2 | 1.53756E-16 |
| x^6 y^4 | -6.75414E-15 |
| x^4 y^6 | 1.44465E-15 |
| x^2 y^8 | -2.02363E-15 |
| x^0 y^10 | -1.72373E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.562 | 49.125 | 0 | 0 | decenter first |
| 38 | 0 | 81.365 | -11.644 | 0 | 0 | decenter first |
| 40 | 0 | 1.476 | -37.479 | 0 | 0 | decenter first |
| 42 | 0 | -1.476 | 37.479 | 0 | 0 | tilts first |
| 43 | 0 | 1.476 | -37.479 | 0 | 0 | decenter first |
| 45 | 0 | -1.476 | 37.479 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 37.516 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.494) and (4.928, 4.494) | 178.73 |  | 1.8 | printed | text before table 17 |

## Printed but not compared

- Focal lengths of the single lenses: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With a round stop of the printed diameter the picture is sharp on the screen, and its size
  agrees with the printed magnification.
- The table of the patent gives a shift in y and a tilt for each mirror relative to the surface
  before. A positive angle there turns the axis towards +y, so the signs of the tilts are reversed
  here.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light
  reaches the freeform mirror in the right place only if the element lies on the side given here.
- For the cover plate the patent says "only surface is eccentric": the shift and tilt hold for that
  surface alone. So each of its faces stands between two coordinate breaks, and the second one
  undoes the first.
- The cover plate is curved in the XZ plane only.
- The aperture comes from the printed diameter of the stop. The patent gives no F-number for the
  examples.
