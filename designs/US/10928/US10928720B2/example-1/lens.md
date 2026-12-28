# Projector lens with a freeform mirror, 17 lenses

- lens: US10928720B2/example-1
- source: US10928720B2
- example: numerical example 1, tables 7 to 11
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
- Stop: surface 12, diameter 10.616.
- Fields, object height in mm as (x, y): (0, 1.625), (4.928, 1.625), (0, 4.706), (4.928, 4.706), (0,
  7.787), (4.928, 7.787).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 12.436 | air | glass block |
| 4 | even asphere | 19.296 | 6.273 | 1.52501 / 70.33 |  |
| 5 | even asphere | -224.335 | 2.147 | air |  |
| 6 | sphere | 16.655 | 1.400 | 2.00069 / 25.46 |  |
| 7 | sphere | 9.910 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -19.320 | 1.500 | 1.95375 / 32.32 |  |
| 9 | sphere | 61.985 | 0.919 | air |  |
| 10 | sphere | 29.507 | 3.500 | 1.79925 / 24.62 |  |
| 11 | sphere | -165.417 | 17.849 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -173.682 | 3.000 | 1.79925 / 24.62 |  |
| 14 | sphere | -41.734 | 31.358 | air |  |
| 15 | sphere | -14.682 | 0.700 | 1.88660 / 34.95 |  |
| 16 | sphere | -23.719 | 0.100 | air |  |
| 17 | sphere | 45.923 | 6.405 | 1.69895 / 30.05 |  |
| 18 | sphere | 104.036 | 2.802 | air |  |
| 19 | sphere | 57.204 | 8.933 | 1.74077 / 27.76 |  |
| 20 | sphere | -112.308 | 5.557 | air |  |
| 21 | sphere | -55.677 | 0.700 | 1.95375 / 32.32 |  |
| 22 | sphere | -168.141 | 4.478 | air |  |
| 23 | sphere | 27.973 | 13.457 | 1.66672 / 48.30 |  |
| 24 | sphere | 588.073 | 2.000 | 1.94595 / 17.98 |  |
| 25 | sphere | 98.856 | 3.202 | air |  |
| 26 | even asphere | -84.007 | 2.000 | 1.58699 / 59.48 |  |
| 27 | even asphere | 79.165 | 4.330 | air |  |
| 28 | sphere | -50.167 | 5.987 | 1.92286 / 20.88 |  |
| 29 | sphere | 287.559 | 2.120 | air |  |
| 30 | sphere | -629.065 | 3.347 | 1.92286 / 20.88 |  |
| 31 | sphere | 58.359 | 7.969 | air |  |
| 32 | sphere | -443.446 | 11.681 | 1.51680 / 64.20 |  |
| 33 | sphere | -30.585 | 1.267 | air |  |
| 34 | even asphere | -74.073 | 5.000 | 1.49700 / 81.35 |  |
| 35 | even asphere | -39.092 | 0.100 | air |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -52.176 | -44.406 | mirror | freeform mirror, surface 36 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 6.157 | mirror | flat mirror, surface 37 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | toroid | y: infinity, x: -118.000 | 0 | 1.51680 / 64.20 | cover plate, surface 38 in the patent |
| 42 | coordinate break |  | 2.000 |  |  |
| 43 | coordinate break |  | 0 |  |  |
| 44 | toroid | y: infinity, x: -120.000 | 0 | air | cover plate, surface 39 in the patent |
| 45 | coordinate break |  | 391.876 |  |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.19521 | 3.5196E-05 | -4.1406E-08 | -6.2707E-10 | 2.5897E-12 | 2.0232E-14 | -7.2426E-17 | -6.3291E-19 |
| 5 | 0 | 5.2759E-05 | 1.1097E-07 | -2.3736E-09 | 8.7311E-12 | 9.6258E-14 | -1.0955E-15 | 2.5278E-18 |
| 26 | -34.47513 | 2.1713E-05 | -2.2721E-07 | 8.4531E-10 | -1.1482E-12 | 2.6477E-16 | 7.5897E-19 | -4.6731E-22 |
| 27 | 0 | -2.0307E-05 | -9.2964E-08 | 3.9612E-10 | 2.9880E-13 | -2.3769E-15 | 2.9303E-18 | 0 |
| 34 | 1.01114 | -4.1375E-05 | 7.1031E-09 | 7.4628E-11 | 1.8252E-14 | -7.9963E-17 | 1.4165E-20 | 0 |
| 35 | 0.94147 | -2.6093E-05 | -3.6311E-08 | 1.5308E-10 | 9.2802E-14 | -2.7910E-16 | -1.4201E-19 | 3.1546E-22 |

| term | surface 37 |
|---|---|
| K | -3.23129E-01 |
| x^2 y^0 | -9.33315E-04 |
| x^0 y^2 | 1.94316E-02 |
| x^2 y^1 | 2.72714E-05 |
| x^0 y^3 | -6.11867E-04 |
| x^4 y^0 | 3.92587E-06 |
| x^2 y^2 | -4.08928E-06 |
| x^0 y^4 | 1.43237E-05 |
| x^4 y^1 | -6.52247E-07 |
| x^2 y^3 | 6.73798E-08 |
| x^0 y^5 | -1.51017E-07 |
| x^6 y^0 | -4.76182E-09 |
| x^4 y^2 | 4.33680E-08 |
| x^2 y^4 | -4.11527E-09 |
| x^0 y^6 | 1.70566E-10 |
| x^6 y^1 | 6.34230E-10 |
| x^4 y^3 | -1.57154E-09 |
| x^2 y^5 | 3.98685E-10 |
| x^0 y^7 | 1.10333E-11 |
| x^8 y^0 | 3.10386E-13 |
| x^6 y^2 | -3.16843E-11 |
| x^4 y^4 | 3.17090E-11 |
| x^2 y^6 | -1.66081E-11 |
| x^0 y^8 | -3.24419E-14 |
| x^8 y^1 | -4.29770E-14 |
| x^6 y^3 | 7.40632E-13 |
| x^4 y^5 | -3.30054E-13 |
| x^2 y^7 | 2.95486E-13 |
| x^0 y^9 | 6.70869E-16 |
| x^10 y^0 | 4.12846E-16 |
| x^8 y^2 | 2.30353E-16 |
| x^6 y^4 | -6.94285E-15 |
| x^4 y^6 | 1.43920E-15 |
| x^2 y^8 | -2.03654E-15 |
| x^0 y^10 | -1.54657E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 36 | 0 | -44.878 | 49.899 | 0 | 0 | decenter first |
| 38 | 0 | 82.094 | -5.083 | 0 | 0 | decenter first |
| 40 | 0 | 0.809 | -44.816 | 0 | 0 | decenter first |
| 42 | 0 | -0.809 | 44.816 | 0 | 0 | tilts first |
| 43 | 0 | 0.809 | -44.816 | 0 | 0 | decenter first |
| 45 | 0 | -0.809 | 44.816 | 0 | 0 | tilts first |
| 46 | 0 | 0 | 45.175 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.706) and (4.928, 4.706) | 178.75 |  | 1.8 | printed | text before table 7 |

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
