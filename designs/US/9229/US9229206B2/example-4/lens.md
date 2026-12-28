# Projector lens with a freeform mirror, 14 lenses

- lens: US9229206B2/example-4
- source: US9229206B2
- example: practical example 4, tables 14 to 18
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
10. Two of the lens surfaces are XY polynomials too. The picture element lies beside the axis. The
size and sharpness of the picture test every coefficient.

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
| 1 | 80 | 7.336 | 4.269 | 7.034 | 116.367 | -501.093 |
| 2 | 48 | 1.650 | 6.565 | 7.690 | 119.101 | -322.591 |

The spaces d change with the size of the picture. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | 1.5168 / 64.1 | glass block |
| 2 | sphere | infinity | 28.000 | air | glass block |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 46.301 | 3.803 | 1.49171 / 74.92 | surface 3 in the patent |
| 5 | sphere | -28.587 | 0.300 | air | surface 4 in the patent |
| 6 | sphere | 12.13 | 1.182 | 1.81440 / 24.66 | surface 5 in the patent |
| 7 | sphere | 11.847 | 2.497 | air | surface 6 in the patent |
| 8 | sphere | 34.137 | 3.356 | 1.49738 / 81.49 | surface 7 in the patent |
| 9 | sphere | -17.379 | 0.800 | 1.80619 / 33.63 | surface 8 in the patent |
| 10 | sphere | -37.773 | 4.594 | air | stop, surface 9 in the patent |
| 11 | sphere | 19.113 | 5.366 | 1.49700 / 81.61 | surface 10 in the patent |
| 12 | sphere | -1325.078 | 2.373 | air | surface 11 in the patent |
| 13 | sphere | -33.822 | 2.112 | 1.87790 / 33.80 | surface 12 in the patent |
| 14 | sphere | 22.871 | 3.604 | air | surface 13 in the patent |
| 15 | sphere | -40.455 | 5.522 | 1.55719 / 44.57 | surface 14 in the patent |
| 16 | sphere | -10.367 | 1.155 | 1.89710 / 36.42 | surface 15 in the patent |
| 17 | sphere | -21.305 | 0.300 | air | surface 16 in the patent |
| 18 | sphere | 732.368 | 9.169 | 1.77335 / 27.19 | surface 17 in the patent |
| 19 | sphere | -34.433 | d19 | air | surface 18 in the patent |
| 20 | sphere | 47.341 | 3.312 | 1.72574 / 49.76 | surface 19 in the patent |
| 21 | sphere | 99.437 | d21 | air | surface 20 in the patent |
| 22 | sphere | -135.534 | 1.000 | 1.70971 / 51.80 | surface 21 in the patent |
| 23 | sphere | 141.928 | 6.694 | air | surface 22 in the patent |
| 24 | sphere | -57.0 | 1.500 | 1.49700 / 81.61 | surface 23 in the patent |
| 25 | sphere | 327.935 | d25 | air | surface 24 in the patent |
| 26 | even asphere | -39.083 | 3.286 | 1.57257 / 65.11 | surface 25 in the patent |
| 27 | even asphere | 58.260 | 1.574 | air | surface 26 in the patent |
| 28 | XY polynomial | 46.315 | 5.909 | 1.53233 / 50.61 | freeform lens, surface 27 in the patent |
| 29 | XY polynomial | -59.705 | 0 | air | freeform lens, surface 28 in the patent |
| 30 | coordinate break |  | d30 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 29 in the patent |
| 33 | coordinate break |  | d33 |  |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 26 | 0 | 1.146523E-05 | 3.709642E-09 |
| 27 | 0 | -2.340761E-05 | 1.778994E-08 |

| term | surface 28 | surface 29 | surface 32 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -2.664947E-04 | 2.16250E-03 | -0.009202379 |
| x^0 y^2 | -1.48875E-03 | 1.03667E-03 | -0.009264533 |
| x^2 y^1 | 4.12550E-05 | 6.62277E-06 | 3.11425E-06 |
| x^0 y^3 | -1.64083E-05 | 1.10635E-05 | -2.6808E-05 |
| x^4 y^0 | -1.59191E-05 | 1.20053E-05 | 4.44598E-07 |
| x^2 y^2 | -3.32462E-05 | 1.78769E-05 | 1.09388E-06 |
| x^0 y^4 | -1.40916E-05 | 1.51814E-05 | -9.20382E-07 |
| x^4 y^1 | -1.49775E-07 | -1.02445E-07 | -1.00919E-10 |
| x^2 y^3 | 1.10670E-08 | -7.63040E-08 | 2.3987E-08 |
| x^0 y^5 | -1.46802E-08 | 6.80352E-09 | -2.44208E-08 |
| x^6 y^0 | 1.21762E-08 | -2.20486E-10 | -1.42802E-10 |
| x^4 y^2 | 9.81435E-09 | -2.05658E-08 | -2.96626E-10 |
| x^2 y^4 | 1.63120E-08 | -1.71142E-08 | 4.94399E-10 |
| x^0 y^6 | 3.67243E-09 | -7.67399E-09 | -2.48109E-10 |
| x^6 y^1 |  |  | -5.16921E-13 |
| x^4 y^3 |  |  | -4.19819E-12 |
| x^2 y^5 |  |  | 7.94908E-12 |
| x^0 y^7 |  |  | 3.50774E-13 |
| x^8 y^0 |  |  | 2.76194E-14 |
| x^6 y^2 |  |  | 3.07744E-14 |
| x^4 y^4 |  |  | -7.74441E-14 |
| x^2 y^6 |  |  | 1.57093E-14 |
| x^0 y^8 |  |  | 1.64395E-14 |
| x^8 y^1 |  |  | 1.31734E-16 |
| x^6 y^3 |  |  | 1.39695E-16 |
| x^4 y^5 |  |  | -1.48897E-15 |
| x^2 y^7 |  |  | -7.83048E-16 |
| x^0 y^9 |  |  | 1.76746E-17 |
| x^10 y^0 |  |  | -2.46671E-18 |
| x^8 y^2 |  |  | -6.04987E-19 |
| x^6 y^4 |  |  | -3.00331E-18 |
| x^4 y^6 |  |  | -1.03216E-17 |
| x^2 y^8 |  |  | -5.66758E-18 |
| x^0 y^10 |  |  | -4.766284E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.325 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 1.325 | 0 | 0 | 0 | decenter first |
| 31 | 0 | -1.630 | 0.049 | 0 | 0 | decenter first |
| 33 | 0 | 1.630 | -0.049 | 0 | 0 | tilts first |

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
- Corrected: the radius of surface 6 is 12.13. The patent prints it with two digits only, 1.2E+01.
  This rounding blurs the whole picture evenly, by 10 mm. The value given here is the one that makes
  the picture sharp; both positions ask for the same value, and it rounds to the printed one.
- Corrected: the x^2 y^4 term of the first freeform surface (27 in the patent) is 1.63120E-08. The
  patent prints 1.63120E-07. With the printed value the corners of the picture are blurred by more
  than 50 mm. A fit of this term alone gives 1.70E-08.
- The mirror tilt of 0.049 deg is so small that the picture does not show its sign. The sign is that
  of the other examples.
- For the two freeform lens surfaces the radius comes from the table of the lens data, though the
  table of the coefficients says "C 0".
- The patent gives the shift in y of every surface relative to the first one. A positive angle there
  turns the axis towards +y, so the sign of the tilt is reversed here. The mirror stands between two
  coordinate breaks, and the second one undoes the first.
- The size of the picture element is not printed. The fields here belong to one of 14 x 8 mm that
  begins at y = 0; with it the picture has the printed diagonal within a few percent.
- US10025173B2 is a continuation with the same tables.
