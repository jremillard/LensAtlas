# Projector lens with a freeform mirror, 14 lenses

- lens: US9229206B2/example-1
- source: US9229206B2
- example: practical example 1, tables 1 to 4
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by Ricoh, from the patent "Projection
optical system and image projection apparatus". 14 lenses make a real image in front of a concave
freeform mirror, and the mirror throws it on the screen. The mirror is an XY polynomial up to order
10. The picture element lies beside the axis. The size and sharpness of the picture test every
coefficient.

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
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 1.000 from surface 1.
- Stop: surface 10, diameter 11.9.
- Fields, object height in mm as (x, y): (0, 0), (7, 0), (0, 4), (7, 4), (0, 8), (7, 8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 34, plane.

| position | diagonal of the picture (inch) | d19 | d21 | d25 | d30 | d33 |
|---|---|---|---|---|---|---|
| 1 | 80 | 7.265 | 5.547 | 2.276 | 121.944 | -500.963 |
| 2 | 48 | 1.650 | 7.183 | 3.050 | 125.150 | -322.605 |

The spaces d change with the size of the picture. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | 1.5168 / 64.1 | glass block |
| 2 | sphere | infinity | 28.000 | air | glass block |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 46.159 | 3.731 | 1.49369 / 73.25 | surface 3 in the patent |
| 5 | sphere | -28.665 | 0.300 | air | surface 4 in the patent |
| 6 | sphere | 12.42 | 1.198 | 1.69148 / 29.86 | surface 5 in the patent |
| 7 | sphere | 12.428 | 2.350 | air | surface 6 in the patent |
| 8 | sphere | 34.822 | 3.311 | 1.49758 / 78.28 | surface 7 in the patent |
| 9 | sphere | -17.689 | 0.800 | 1.81082 / 35.58 | surface 8 in the patent |
| 10 | sphere | -38.733 | 4.200 | air | stop, surface 9 in the patent |
| 11 | sphere | 20.565 | 5.047 | 1.49924 / 80.91 | surface 10 in the patent |
| 12 | sphere | -151.525 | 2.378 | air | surface 11 in the patent |
| 13 | sphere | -27.076 | 1.764 | 1.87471 / 30.31 | surface 12 in the patent |
| 14 | sphere | 25.218 | 3.943 | air | surface 13 in the patent |
| 15 | sphere | -40.902 | 6.138 | 1.55366 / 45.31 | surface 14 in the patent |
| 16 | sphere | -10.244 | 0.700 | 1.90187 / 36.00 | surface 15 in the patent |
| 17 | sphere | -21.305 | 0.300 | air | surface 16 in the patent |
| 18 | sphere | -121.747 | 5.239 | 1.76680 / 26.24 | surface 17 in the patent |
| 19 | sphere | -23.712 | d19 | air | surface 18 in the patent |
| 20 | sphere | 65.608 | 4.218 | 1.67949 / 41.74 | surface 19 in the patent |
| 21 | sphere | -216.256 | d21 | air | surface 20 in the patent |
| 22 | sphere | -41.664 | 1.000 | 1.80786 / 46.94 | surface 21 in the patent |
| 23 | sphere | 1414.022 | 8.154 | air | surface 22 in the patent |
| 24 | even asphere | -25.9 | 2.602 | 1.49700 / 81.61 | surface 23 in the patent |
| 25 | even asphere | -100.696 | d25 | air | surface 24 in the patent |
| 26 | even asphere | -41.716 | 10.170 | 1.55985 / 67.14 | surface 25 in the patent |
| 27 | even asphere | 99.790 | 1.616 | air | surface 26 in the patent |
| 28 | even asphere | 58.812 | 4.748 | 1.48749 / 70.24 | surface 27 in the patent |
| 29 | even asphere | -51.020 | 0 | air | surface 28 in the patent |
| 30 | coordinate break |  | d30 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 29 in the patent |
| 33 | coordinate break |  | d33 |  |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 24 | 0 | -3.314017E-07 | 3.964552E-08 |
| 25 | 0 | -2.102474E-05 | 1.290857E-08 |
| 26 | 0 | 7.964670E-06 | -9.337855E-10 |
| 27 | 0 | -2.337093E-05 | 1.923529E-08 |
| 28 | 0 | -1.547141E-05 | 3.95416E-09 |
| 29 | 0 | 1.650895E-05 | -8.513753E-09 |

| term | surface 32 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.009397013 |
| x^0 y^2 | -0.009798894 |
| x^2 y^1 | 6.64898E-06 |
| x^0 y^3 | -3.06234E-05 |
| x^4 y^0 | 5.66565E-07 |
| x^2 y^2 | 1.17146E-06 |
| x^0 y^4 | -9.07759E-07 |
| x^4 y^1 | 2.22933E-10 |
| x^2 y^3 | 2.25472E-08 |
| x^0 y^5 | -2.41754E-08 |
| x^6 y^0 | -1.651E-10 |
| x^4 y^2 | -2.98557E-10 |
| x^2 y^4 | 4.85951E-10 |
| x^0 y^6 | -2.48765E-10 |
| x^6 y^1 | -4.31617E-13 |
| x^4 y^3 | -4.0559E-12 |
| x^2 y^5 | 8.08901E-12 |
| x^0 y^7 | 3.42835E-13 |
| x^8 y^0 | 3.06424E-14 |
| x^6 y^2 | 3.24615E-14 |
| x^4 y^4 | -7.87989E-14 |
| x^2 y^6 | 1.50098E-14 |
| x^0 y^8 | 1.65738E-14 |
| x^8 y^1 | 8.69625E-17 |
| x^6 y^3 | 1.42151E-16 |
| x^4 y^5 | -1.496E-15 |
| x^2 y^7 | -7.8675E-16 |
| x^0 y^9 | 1.69283E-17 |
| x^10 y^0 | -2.65386E-18 |
| x^8 y^2 | -1.28946E-18 |
| x^6 y^4 | -2.47324E-18 |
| x^4 y^6 | -9.95358E-18 |
| x^2 y^8 | -5.50136E-18 |
| x^0 y^10 | -4.869580E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.236 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 1.236 | 0 | 0 | 0 | decenter first |
| 31 | 0 | 0.498 | -1.782 | 0 | 0 | decenter first |
| 33 | 0 | -0.498 | 1.782 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | width of the picture in position 1 over that in position 2: chief rays of the object points (-7, 4) and (7, 4) | positions 1 and 2 | 1.667 |  | 0.03 | printed | heading of the table of the spaces: 80 and 48 inches |

## Printed but not compared

- The throw ratio, 0.29 in example 1: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the corrections below the picture is sharp and rectangular in both positions: the
  spots have an RMS radius of about 1 mm on a picture that is more than 1 m wide.
- Corrected: the radius of surface 6 is 12.42. The patent prints it with two digits only, 1.2E+01.
  This rounding blurs the whole picture evenly, by 27 mm. The value given here is the one that makes
  the picture sharp; both positions ask for the same value, and it rounds to the printed one.
- The radius of surface 23 of the patent is also printed with few digits, -2.59E+01.
- The patent gives the shift in y of every surface relative to the first one. A positive angle there
  turns the axis towards +y, so the sign of the tilt is reversed here. The mirror stands between two
  coordinate breaks, and the second one undoes the first.
- The size of the picture element is not printed. The fields here belong to one of 14 x 8 mm that
  begins at y = 0; with it the picture has the printed diagonal within a few percent.
- US10025173B2 is a continuation with the same tables.
