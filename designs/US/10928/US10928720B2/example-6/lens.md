# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-6
- source: US10928720B2
- example: numerical example 6, tables 32 to 36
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
- Stop: surface 12, diameter 9.815.
- Fields, object height in mm as (x, y): (0, 1.235), (4.928, 1.235), (0, 4.316), (4.928, 4.316), (0,
  7.397), (4.928, 7.397).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 10.500 | air | glass block |
| 4 | even asphere | 19.670 | 7.945 | 1.52501 / 70.33 |  |
| 5 | even asphere | -125.519 | 0.471 | air |  |
| 6 | sphere | 16.500 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 10.156 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -19.333 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 63.186 | 0.100 | air |  |
| 10 | sphere | 29.838 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -178.709 | 16.837 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -174.667 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -40.726 | 30.327 | air |  |
| 15 | sphere | -14.616 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -22.625 | 0.100 | air |  |
| 17 | sphere | 46.162 | 8.089 | 1.69895 / 30.05 |  |
| 18 | sphere | 102.793 | 2.527 | air |  |
| 19 | sphere | 57.275 | 8.283 | 1.74077 / 27.76 |  |
| 20 | sphere | -111.788 | 5.884 | air |  |
| 21 | sphere | -56.149 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -164.252 | 2.345 | air |  |
| 23 | sphere | 28.252 | 13.610 | 1.66672 / 48.30 |  |
| 24 | sphere | 1284.756 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 91.810 | 3.425 | air |  |
| 26 | even asphere | -96.769 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 74.796 | 4.067 | air |  |
| 28 | sphere | -52.052 | 4.715 | 1.92286 / 20.88 |  |
| 29 | sphere | 375.133 | 1.055 | air |  |
| 30 | sphere | -2624.592 | 4.558 | 1.92286 / 20.88 |  |
| 31 | sphere | 69.222 | 8.306 | air |  |
| 32 | sphere | 1819.292 | 12.502 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.958 | 1.937 | air |  |
| 34 | even asphere | -60.283 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -38.646 | 0.233 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -51.479 | -37.762 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 3.340 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 341.992 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.09615 | 2.2977E-05 | -5.5246E-08 | -7.1339E-10 | 1.6517E-12 | 1.7154E-14 | -6.4873E-17 | -8.2306E-19 |
| 5 | 0 | 4.0141E-05 | 4.3571E-08 | -2.5813E-09 | 8.9540E-12 | 9.8331E-14 | -1.1427E-15 | 2.2252E-18 |
| 26 | -21.02499 | 2.1317E-05 | -2.2786E-07 | 8.4204E-10 | -1.1580E-12 | 2.4716E-16 | 7.4987E-19 | -4.1121E-22 |
| 27 | 0 | -1.9014E-05 | -9.2176E-08 | 3.9422E-10 | 2.9042E-13 | -2.4057E-15 | 2.7462E-18 | 0 |
| 34 | 2.85923 | -4.2384E-05 | 7.5389E-09 | 7.3989E-11 | 1.2492E-14 | -9.3983E-17 | -5.1559E-21 | 0 |
| 35 | 1.21210 | -2.7623E-05 | -3.7853E-08 | 1.4741E-10 | 8.7707E-14 | -2.7824E-16 | -1.3385E-19 | 3.3445E-22 |

| term | surface 37 |
|---|---|
| K | -0.323129172 |
| x^2 y^0 | -6.23280E-04 |
| x^0 y^2 | 2.00790E-02 |
| x^2 y^1 | 1.49643E-05 |
| x^0 y^3 | -6.11275E-04 |
| x^4 y^0 | 4.13166E-06 |
| x^2 y^2 | -4.15103E-06 |
| x^0 y^4 | 1.42254E-05 |
| x^4 y^1 | -6.56844E-07 |
| x^2 y^3 | 7.15579E-08 |
| x^0 y^5 | -1.51593E-07 |
| x^6 y^0 | -4.53075E-09 |
| x^4 y^2 | 4.32230E-08 |
| x^2 y^4 | -4.15296E-09 |
| x^0 y^6 | 1.82327E-10 |
| x^6 y^1 | 6.29938E-10 |
| x^4 y^3 | -1.56693E-09 |
| x^2 y^5 | 3.96413E-10 |
| x^0 y^7 | 1.13772E-11 |
| x^8 y^0 | 4.26144E-13 |
| x^6 y^2 | -3.18203E-11 |
| x^4 y^4 | 3.18392E-11 |
| x^2 y^6 | -1.66627E-11 |
| x^0 y^8 | -2.80620E-14 |
| x^8 y^1 | -4.09888E-14 |
| x^6 y^3 | 7.36045E-13 |
| x^4 y^5 | -3.28021E-13 |
| x^2 y^7 | 2.95076E-13 |
| x^0 y^9 | 6.38235E-16 |
| x^10 y^0 | 1.37111E-17 |
| x^8 y^2 | 6.25114E-16 |
| x^6 y^4 | -6.96875E-15 |
| x^4 y^6 | 1.47701E-15 |
| x^2 y^8 | -2.01372E-15 |
| x^0 y^10 | -1.94879E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.142 | 46.551 | 0 | 0 | decenter first |
| 38 | 0 | 78.157 | -24.066 | 0 | 0 | decenter first |
| 40 | 0 | 6.075 | -22.487 | 0 | 0 | decenter first |
| 42 | 0 | -6.075 | 22.487 | 0 | 0 | tilts first |
| 43 | 0 | 6.075 | -22.487 | 0 | 0 | decenter first |
| 45 | 0 | -6.075 | 22.487 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 22.527 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.316) and (4.928, 4.316) | 177.89 |  | 1.8 | printed | text before table 32 |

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
