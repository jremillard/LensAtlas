# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-5
- source: US10928720B2
- example: numerical example 5, tables 27 to 31
- type: projection lens
- elements: 19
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
- Stop: surface 12, diameter 9.708.
- Fields, object height in mm as (x, y): (0, 1.228), (4.928, 1.228), (0, 4.309), (4.928, 4.309), (0,
  7.39), (4.928, 7.39).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 10.500 | air | glass block |
| 4 | even asphere | 19.560 | 6.057 | 1.52501 / 70.33 |  |
| 5 | even asphere | -107.066 | 1.005 | air |  |
| 6 | sphere | 16.665 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 10.028 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -19.681 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 62.400 | 0.136 | air |  |
| 10 | sphere | 29.822 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -165.720 | 16.771 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -186.348 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -40.462 | 27.632 | air |  |
| 15 | sphere | -14.626 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -22.750 | 0.116 | air |  |
| 17 | sphere | 46.093 | 8.836 | 1.69895 / 30.05 |  |
| 18 | sphere | 102.082 | 2.814 | air |  |
| 19 | sphere | 57.300 | 7.370 | 1.74077 / 27.76 |  |
| 20 | sphere | -111.628 | 6.375 | air |  |
| 21 | sphere | -56.329 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -165.340 | 0.563 | air |  |
| 23 | sphere | 28.261 | 13.655 | 1.66672 / 48.30 |  |
| 24 | sphere | 1540.000 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 91.252 | 3.288 | air |  |
| 26 | even asphere | -88.983 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 72.452 | 4.128 | air |  |
| 28 | sphere | -52.386 | 3.581 | 1.92286 / 20.88 |  |
| 29 | sphere | 355.210 | 0.591 | air |  |
| 30 | sphere | -2145.385 | 3.599 | 1.92286 / 20.88 |  |
| 31 | sphere | 66.549 | 8.229 | air |  |
| 32 | sphere | 2087.542 | 12.330 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.567 | 4.693 | air |  |
| 34 | even asphere | -60.815 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -39.298 | 1.672 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -51.703 | -39.501 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 1.785 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 361.827 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.13189 | 3.1065E-05 | -3.1729E-08 | -6.0391E-10 | 1.8902E-12 | 1.4546E-14 | -8.8001E-17 | -6.0974E-19 |
| 5 | 0 | 4.8086E-05 | 1.1310E-07 | -2.3713E-09 | 8.1145E-12 | 8.5755E-14 | -1.1580E-15 | 3.1958E-18 |
| 26 | -19.14192 | 2.1356E-05 | -2.2706E-07 | 8.4448E-10 | -1.1548E-12 | 2.4703E-16 | 7.4229E-19 | -3.8987E-22 |
| 27 | 0 | -1.8803E-05 | -9.3127E-08 | 3.9031E-10 | 2.8436E-13 | -2.3921E-15 | 2.9225E-18 | 0 |
| 34 | 3.14126 | -4.2293E-05 | 5.7493E-09 | 7.0480E-11 | 1.2087E-14 | -9.0111E-17 | -1.4474E-21 | 0 |
| 35 | 1.11382 | -2.7395E-05 | -3.7949E-08 | 1.4980E-10 | 8.8878E-14 | -2.8287E-16 | -1.4430E-19 | 3.2275E-22 |

| term | surface 37 |
|---|---|
| K | -0.323129172 |
| x^2 y^0 | -6.67904E-04 |
| x^0 y^2 | 1.98391E-02 |
| x^2 y^1 | 1.90060E-05 |
| x^0 y^3 | -6.12416E-04 |
| x^4 y^0 | 4.07716E-06 |
| x^2 y^2 | -4.08357E-06 |
| x^0 y^4 | 1.42701E-05 |
| x^4 y^1 | -6.53618E-07 |
| x^2 y^3 | 6.90884E-08 |
| x^0 y^5 | -1.51300E-07 |
| x^6 y^0 | -4.66365E-09 |
| x^4 y^2 | 4.32986E-08 |
| x^2 y^4 | -4.15626E-09 |
| x^0 y^6 | 1.80439E-10 |
| x^6 y^1 | 6.32044E-10 |
| x^4 y^3 | -1.56726E-09 |
| x^2 y^5 | 3.97113E-10 |
| x^0 y^7 | 1.12575E-11 |
| x^8 y^0 | 3.42619E-13 |
| x^6 y^2 | -3.17997E-11 |
| x^4 y^4 | 3.17576E-11 |
| x^2 y^6 | -1.66474E-11 |
| x^0 y^8 | -3.02820E-14 |
| x^8 y^1 | -3.87485E-14 |
| x^6 y^3 | 7.35759E-13 |
| x^4 y^5 | -3.28651E-13 |
| x^2 y^7 | 2.95213E-13 |
| x^0 y^9 | 6.28877E-16 |
| x^10 y^0 | 3.05350E-16 |
| x^8 y^2 | 3.48960E-16 |
| x^6 y^4 | -6.84263E-15 |
| x^4 y^6 | 1.46814E-15 |
| x^2 y^8 | -2.01645E-15 |
| x^0 y^10 | -1.85571E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.385 | 47.120 | 0 | 0 | decenter first |
| 38 | 0 | 81.395 | -19.677 | 0 | 0 | decenter first |
| 40 | 0 | 6.320 | -27.443 | 0 | 0 | decenter first |
| 42 | 0 | -6.320 | 27.443 | 0 | 0 | tilts first |
| 43 | 0 | 6.320 | -27.443 | 0 | 0 | decenter first |
| 45 | 0 | -6.320 | 27.443 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 27.562 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.309) and (4.928, 4.309) | 177.72 |  | 1.8 | printed | text before table 27 |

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
