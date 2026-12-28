# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-4
- source: US10928720B2
- example: numerical example 4, tables 22 to 26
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
- Stop: surface 12, diameter 9.622.
- Fields, object height in mm as (x, y): (0, 1.217), (4.928, 1.217), (0, 4.298), (4.928, 4.298), (0,
  7.379), (4.928, 7.379).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 10.500 | air | glass block |
| 4 | even asphere | 19.552 | 6.807 | 1.52501 / 70.33 |  |
| 5 | even asphere | -101.743 | 0.537 | air |  |
| 6 | sphere | 16.685 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 10.003 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -19.911 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 61.956 | 0.135 | air |  |
| 10 | sphere | 30.019 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -159.218 | 15.915 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -193.077 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -40.457 | 28.159 | air |  |
| 15 | sphere | -14.646 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -22.871 | 0.100 | air |  |
| 17 | sphere | 46.192 | 6.539 | 1.69895 / 30.05 |  |
| 18 | sphere | 101.479 | 3.686 | air |  |
| 19 | sphere | 57.300 | 9.259 | 1.74077 / 27.76 |  |
| 20 | sphere | -112.543 | 5.733 | air |  |
| 21 | sphere | -56.052 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -166.857 | 0.266 | air |  |
| 23 | sphere | 28.265 | 13.831 | 1.66672 / 48.30 |  |
| 24 | sphere | 1248.247 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 92.491 | 3.353 | air |  |
| 26 | even asphere | -77.794 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 71.827 | 4.447 | air |  |
| 28 | sphere | -52.909 | 2.854 | 1.92286 / 20.88 |  |
| 29 | sphere | 364.486 | 0.628 | air |  |
| 30 | sphere | -1423.805 | 2.546 | 1.92286 / 20.88 |  |
| 31 | sphere | 67.145 | 8.220 | air |  |
| 32 | sphere | -183971.524 | 12.445 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.110 | 4.333 | air |  |
| 34 | even asphere | -59.744 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -40.226 | 0.396 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -51.943 | -40.328 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 4.531 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 382.359 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.03592 | 3.0596E-05 | -5.7430E-08 | -7.1940E-10 | 1.2522E-12 | 9.5474E-15 | -1.0882E-16 | -5.0225E-19 |
| 5 | 0 | 4.5292E-05 | 9.7830E-08 | -2.8495E-09 | 7.7405E-12 | 8.5288E-14 | -1.1489E-15 | 3.1965E-18 |
| 26 | -20.36291 | 2.1496E-05 | -2.2651E-07 | 8.4646E-10 | -1.1496E-12 | 2.5722E-16 | 7.4643E-19 | -4.7239E-22 |
| 27 | 0 | -1.8814E-05 | -9.3748E-08 | 3.8987E-10 | 2.9053E-13 | -2.3562E-15 | 3.0539E-18 | 0 |
| 34 | 3.44467 | -4.3557E-05 | 7.0969E-09 | 6.8579E-11 | 1.4187E-14 | -7.7678E-17 | 1.7439E-20 | 0 |
| 35 | 1.03557 | -2.6635E-05 | -3.9962E-08 | 1.5063E-10 | 8.8729E-14 | -2.8512E-16 | -1.4473E-19 | 3.2900E-22 |

| term | surface 37 |
|---|---|
| K | -0.323129172 |
| x^2 y^0 | -7.45784E-04 |
| x^0 y^2 | 1.96755E-02 |
| x^2 y^1 | 2.12715E-05 |
| x^0 y^3 | -6.13249E-04 |
| x^4 y^0 | 4.01839E-06 |
| x^2 y^2 | -4.06156E-06 |
| x^0 y^4 | 1.42515E-05 |
| x^4 y^1 | -6.53147E-07 |
| x^2 y^3 | 6.93195E-08 |
| x^0 y^5 | -1.50962E-07 |
| x^6 y^0 | -4.70474E-09 |
| x^4 y^2 | 4.33399E-08 |
| x^2 y^4 | -4.13645E-09 |
| x^0 y^6 | 1.78736E-10 |
| x^6 y^1 | 6.31607E-10 |
| x^4 y^3 | -1.56786E-09 |
| x^2 y^5 | 3.97620E-10 |
| x^0 y^7 | 1.11950E-11 |
| x^8 y^0 | 3.53292E-13 |
| x^6 y^2 | -3.17444E-11 |
| x^4 y^4 | 3.16856E-11 |
| x^2 y^6 | -1.66354E-11 |
| x^0 y^8 | -3.13772E-14 |
| x^8 y^1 | -4.26010E-14 |
| x^6 y^3 | 7.38069E-13 |
| x^4 y^5 | -3.30051E-13 |
| x^2 y^7 | 2.95314E-13 |
| x^0 y^9 | 6.22989E-16 |
| x^10 y^0 | 3.90045E-16 |
| x^8 y^2 | 3.09454E-16 |
| x^6 y^4 | -6.83924E-15 |
| x^4 y^6 | 1.46980E-15 |
| x^2 y^8 | -2.02007E-15 |
| x^0 y^10 | -1.82094E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.506 | 47.941 | 0 | 0 | decenter first |
| 38 | 0 | 81.208 | -15.659 | 0 | 0 | decenter first |
| 40 | 0 | 0.945 | -32.282 | 0 | 0 | decenter first |
| 42 | 0 | -0.945 | 32.282 | 0 | 0 | tilts first |
| 43 | 0 | 0.945 | -32.282 | 0 | 0 | decenter first |
| 45 | 0 | -0.945 | 32.282 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 32.479 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.298) and (4.928, 4.298) | 178.93 |  | 1.8 | printed | text before table 22 |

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
