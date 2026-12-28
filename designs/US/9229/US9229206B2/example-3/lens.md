# Projector lens with a freeform mirror, 16 lenses

- lens: US9229206B2/example-3
- source: US9229206B2
- example: practical example 3, tables 10 to 13
- type: projection lens
- elements: 17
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
optical system and image projection apparatus". 16 lenses make a real image in front of a concave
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
- Stop: surface 5, diameter 12.7.
- Fields, object height in mm as (x, y): (0, 0), (7, 0), (0, 4), (7, 4), (0, 8), (7, 8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 38, plane.

| position | diagonal of the picture (inch) | d21 | d27 | d29 | d34 | d37 |
|---|---|---|---|---|---|---|
| 1 | 110 | 3.567 | 6.558 | 4.517 | 152.118 | -618.8215 |
| 2 | 60 | 1.353 | 7.558 | 3.144 | 154.704 | -359.006 |

The spaces d change with the size of the picture. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 30.000 | air | surface 1 in the patent |
| 3 | sphere | 40.247 | 2.097 | 1.53027 / 72.84 | surface 2 in the patent |
| 4 | sphere | -39.983 | 0.100 | air | surface 3 in the patent |
| 5 | sphere | infinity | 0.706 | air | stop |
| 6 | sphere | 38.430 | 6.008 | 1.93654 / 18.13 | surface 4 in the patent |
| 7 | sphere | -16.750 | 0.771 | 1.92387 / 25.51 | surface 5 in the patent |
| 8 | sphere | 20.343 | 0.845 | air | surface 6 in the patent |
| 9 | sphere | 22.909 | 2.238 | 1.51238 / 77.16 | surface 7 in the patent |
| 10 | sphere | -249.524 | 1.455 | air | surface 8 in the patent |
| 11 | sphere | -21.521 | 3.101 | 1.58583 / 63.21 | surface 9 in the patent |
| 12 | sphere | -11.128 | 0.542 | 1.92269 / 22.23 | surface 10 in the patent |
| 13 | sphere | -30.526 | 0.145 | air | surface 11 in the patent |
| 14 | sphere | 329.506 | 4.595 | 1.54662 / 66.14 | surface 12 in the patent |
| 15 | sphere | -19.051 | 9.244 | air | surface 13 in the patent |
| 16 | sphere | -182.376 | 9.007 | 1.80429 / 36.30 | surface 14 in the patent |
| 17 | sphere | 103.786 | 1.383 | air | surface 15 in the patent |
| 18 | sphere | -358.794 | 4.785 | 1.67736 / 47.38 | surface 16 in the patent |
| 19 | sphere | -38.222 | 5.112 | air | surface 17 in the patent |
| 20 | sphere | -18.265 | 1.483 | 1.58541 / 63.27 | surface 18 in the patent |
| 21 | sphere | -27.683 | d21 | air | surface 19 in the patent |
| 22 | sphere | 110.081 | 3.236 | 1.80277 / 47.14 | surface 20 in the patent |
| 23 | sphere | -387 | 0.100 | air | surface 21 in the patent |
| 24 | sphere | 41.483 | 1.000 | 1.85296 / 19.68 | surface 22 in the patent |
| 25 | sphere | 30.231 | 5.289 | air | surface 23 in the patent |
| 26 | sphere | 55.108 | 11.482 | 1.73352 / 23.33 | surface 24 in the patent |
| 27 | sphere | -104.652 | d27 | air | surface 25 in the patent |
| 28 | sphere | -31.590 | 10.000 | 1.83007 / 40.79 | surface 26 in the patent |
| 29 | sphere | -36.486 | d29 | air | surface 27 in the patent |
| 30 | even asphere | -34.888 | 2.239 | 1.56413 / 66.43 | surface 28 in the patent |
| 31 | even asphere | 438.401 | 4.420 | air | surface 29 in the patent |
| 32 | even asphere | 204.521 | 10.000 | 1.57888 / 64.18 | surface 30 in the patent |
| 33 | even asphere | 32.743 | 0 | air | surface 31 in the patent |
| 34 | coordinate break |  | d34 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 32 in the patent |
| 37 | coordinate break |  | d37 |  |  |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 30 | 0 | -1.112646E-05 | 3.818850E-08 | -3.271360E-11 | 7.397376E-15 | 0 |
| 31 | 0 | -2.306499E-05 | 3.196423E-08 | -2.639339E-11 | 6.159793E-15 | 0 |
| 32 | 0 | 1.000867E-06 | -8.908101E-09 | 8.199618E-12 | -5.411937E-15 | 3.653303E-18 |
| 33 | 0 | -6.536127E-06 | 2.930092E-09 | -1.715305E-11 | 2.079050E-14 | -1.062748E-17 |

| term | surface 36 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.008162347 |
| x^0 y^2 | -0.007772325 |
| x^2 y^1 | 3.87134E-07 |
| x^0 y^3 | -1.23145E-05 |
| x^4 y^0 | 2.87232E-07 |
| x^2 y^2 | 1.07067E-07 |
| x^0 y^4 | -1.23812E-06 |
| x^4 y^1 | 4.66056E-09 |
| x^2 y^3 | 1.26654E-08 |
| x^0 y^5 | -2.94416E-08 |
| x^6 y^0 | -5.70474E-11 |
| x^4 y^2 | 8.33707E-11 |
| x^2 y^4 | 6.53638E-10 |
| x^0 y^6 | -2.432E-10 |
| x^6 y^1 | -7.59183E-13 |
| x^4 y^3 | 9.72391E-13 |
| x^2 y^5 | 1.02222E-11 |
| x^0 y^7 | 5.7967E-13 |
| x^8 y^0 | 5.49488E-15 |
| x^6 y^2 | -1.8664E-14 |
| x^4 y^4 | -8.39046E-14 |
| x^2 y^6 | -1.45991E-15 |
| x^0 y^8 | 1.47902E-14 |
| x^8 y^1 | 1.8447E-17 |
| x^6 y^3 | -6.27241E-16 |
| x^4 y^5 | -1.93413E-15 |
| x^2 y^7 | -1.09419E-15 |
| x^0 y^9 | 4.54593E-18 |
| x^10 y^0 | -2.92942E-19 |
| x^8 y^2 | -7.92767E-19 |
| x^6 y^4 | -5.83237E-18 |
| x^4 y^6 | -1.15249E-17 |
| x^2 y^8 | -6.36972E-18 |
| x^0 y^10 | -3.933418E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.053 | 0 | 0 | 0 | decenter first |
| 34 | 0 | 1.053 | 0 | 0 | 0 | decenter first |
| 35 | 0 | 4.886 | -4.792 | 0 | 0 | decenter first |
| 37 | 0 | -4.886 | 4.792 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | width of the picture in position 1 over that in position 2: chief rays of the object points (-7, 4) and (7, 4) | positions 1 and 2 | 1.833 |  | 0.03 | printed | heading of the table of the spaces: 110 and 60 inches |

## Printed but not compared

- The throw ratio, 0.29 in example 1: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the corrections below the picture is sharp and rectangular in both positions: the
  spots have an RMS radius of about 1 mm on a picture that is more than 1 m wide.
- Corrected: the radius of the last lens surface (31 in the patent) is 32.743. The patent prints
  37.743. With the printed value the picture is blurred by 10 to 80 mm and bent. A fit of this
  radius alone gives 32.735, and then the blur is gone everywhere, in both positions.
- The radius of surface 21 of the patent is printed with three digits, -3.87E+02.
- The patent gives the shift in y of every surface relative to the first one. A positive angle there
  turns the axis towards +y, so the sign of the tilt is reversed here. The mirror stands between two
  coordinate breaks, and the second one undoes the first.
- The size of the picture element is not printed. The fields here belong to one of 14 x 8 mm that
  begins at y = 0; with it the picture has the printed diagonal within a few percent.
- US10025173B2 is a continuation with the same tables.
