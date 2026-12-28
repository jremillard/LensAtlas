# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-2
- source: US10928720B2
- example: numerical example 2, tables 12 to 16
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
- Stop: surface 12, diameter 10.047.
- Fields, object height in mm as (x, y): (0, 1.49), (4.928, 1.49), (0, 4.571), (4.928, 4.571), (0,
  7.652), (4.928, 7.652).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 11.750 | air | glass block |
| 4 | even asphere | 19.685 | 6.423 | 1.52501 / 70.33 |  |
| 5 | even asphere | -107.184 | 1.075 | air |  |
| 6 | sphere | 16.792 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 9.973 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -19.869 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 59.864 | 0.741 | air |  |
| 10 | sphere | 30.044 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -161.721 | 16.464 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -183.503 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -41.089 | 29.395 | air |  |
| 15 | sphere | -14.557 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -23.392 | 0.100 | air |  |
| 17 | sphere | 46.104 | 4.523 | 1.69895 / 30.05 |  |
| 18 | sphere | 103.256 | 3.629 | air |  |
| 19 | sphere | 56.920 | 7.995 | 1.74077 / 27.76 |  |
| 20 | sphere | -112.892 | 5.684 | air |  |
| 21 | sphere | -55.817 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -168.967 | 2.310 | air |  |
| 23 | sphere | 28.068 | 13.651 | 1.66672 / 48.30 |  |
| 24 | sphere | 1333.093 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 93.843 | 3.518 | air |  |
| 26 | even asphere | -68.564 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 72.685 | 4.495 | air |  |
| 28 | sphere | -52.557 | 2.787 | 1.92286 / 20.88 |  |
| 29 | sphere | 358.228 | 0.843 | air |  |
| 30 | sphere | -1218.409 | 2.406 | 1.92286 / 20.88 |  |
| 31 | sphere | 66.308 | 8.057 | air |  |
| 32 | sphere | -669.245 | 11.997 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.597 | 2.717 | air |  |
| 34 | even asphere | -65.351 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -39.577 | 0.100 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -52.273 | -47.015 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 5.049 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 398.443 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.17399 | 3.3685E-05 | -4.1629E-08 | -5.9080E-10 | 2.6320E-12 | 1.9869E-14 | -6.5902E-17 | -4.9623E-19 |
| 5 | 0 | 4.8860E-05 | 1.0676E-07 | -2.3561E-09 | 9.2386E-12 | 9.9416E-14 | -1.0945E-15 | 2.5866E-18 |
| 26 | -24.30963 | 2.1640E-05 | -2.2651E-07 | 8.4645E-10 | -1.1483E-12 | 2.6074E-16 | 7.4835E-19 | -4.9614E-22 |
| 27 | 0 | -1.9435E-05 | -9.4019E-08 | 3.9226E-10 | 3.0019E-13 | -2.3438E-15 | 3.0350E-18 | 0 |
| 34 | 3.04203 | -4.2264E-05 | 4.3602E-09 | 7.1266E-11 | 2.0344E-14 | -7.4820E-17 | 4.6213E-21 | 0 |
| 35 | 0.98583 | -2.7007E-05 | -3.7769E-08 | 1.5138E-10 | 8.8823E-14 | -2.8454E-16 | -1.4345E-19 | 3.2918E-22 |

| term | surface 37 |
|---|---|
| K | -0.323129172 |
| x^2 y^0 | -8.59205E-04 |
| x^0 y^2 | 1.94940E-02 |
| x^2 y^1 | 2.34808E-05 |
| x^0 y^3 | -6.13444E-04 |
| x^4 y^0 | 3.95460E-06 |
| x^2 y^2 | -4.02310E-06 |
| x^0 y^4 | 1.42879E-05 |
| x^4 y^1 | -6.53282E-07 |
| x^2 y^3 | 6.85456E-08 |
| x^0 y^5 | -1.51029E-07 |
| x^6 y^0 | -4.73789E-09 |
| x^4 y^2 | 4.33272E-08 |
| x^2 y^4 | -4.12063E-09 |
| x^0 y^6 | 1.74258E-10 |
| x^6 y^1 | 6.31765E-10 |
| x^4 y^3 | -1.56829E-09 |
| x^2 y^5 | 3.98188E-10 |
| x^0 y^7 | 1.10990E-11 |
| x^8 y^0 | 4.62845E-13 |
| x^6 y^2 | -3.17926E-11 |
| x^4 y^4 | 3.16716E-11 |
| x^2 y^6 | -1.66205E-11 |
| x^0 y^8 | -3.21842E-14 |
| x^8 y^1 | -4.44554E-14 |
| x^6 y^3 | 7.37531E-13 |
| x^4 y^5 | -3.31647E-13 |
| x^2 y^7 | 2.95417E-13 |
| x^0 y^9 | 6.40680E-16 |
| x^10 y^0 | 5.34850E-16 |
| x^8 y^2 | 7.74437E-17 |
| x^6 y^4 | -6.67116E-15 |
| x^4 y^6 | 1.43600E-15 |
| x^2 y^8 | -2.02579E-15 |
| x^0 y^10 | -1.69143E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.649 | 49.340 | 0 | 0 | decenter first |
| 38 | 0 | 82.337 | -9.365 | 0 | 0 | decenter first |
| 40 | 0 | 4.386 | -39.976 | 0 | 0 | decenter first |
| 42 | 0 | -4.386 | 39.976 | 0 | 0 | tilts first |
| 43 | 0 | 4.386 | -39.976 | 0 | 0 | decenter first |
| 45 | 0 | -4.386 | 39.976 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 40.020 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.571) and (4.928, 4.571) | 178.22 |  | 1.8 | printed | text before table 12 |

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
