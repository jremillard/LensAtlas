# Projector lens with a freeform mirror, 13 lenses, folded

- lens: US9229206B2/example-2
- source: US9229206B2
- example: practical example 2, tables 5 to 9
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
optical system and image projection apparatus". 13 lenses make a real image in front of a concave
freeform mirror, and the mirror throws it on the screen. The mirror is an XY polynomial up to order
10. A flat mirror folds the light between the lenses and the freeform mirror. The picture element
lies beside the axis. The size and sharpness of the picture test every coefficient.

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
- Stop: surface 4, diameter 10.8.
- Fields, object height in mm as (x, y): (0, 0), (7, 0), (0, 4), (7, 4), (0, 8), (7, 8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 36, plane.

| position | diagonal of the picture (inch) | d20 | d22 | d26 | d28 | y35 |
|---|---|---|---|---|---|---|
| 1 | 80 | 6.827 | 6.025 | 6.212 | 60.994 | -363 |
| 2 | 48 | 2.000 | 6.188 | 7.616 | 64.255 | -261 |

The spaces d and the shift y change with the size of the picture. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | 1.5168 / 64.1 | glass block |
| 2 | sphere | infinity | 0 | air | glass block |
| 3 | coordinate break |  | 28.000 |  |  |
| 4 | sphere | 313.919 | 1.125 | 1.56574 / 42.91 | stop, surface 3 in the patent |
| 5 | sphere | -41.700 | 0.781 | air | surface 4 in the patent |
| 6 | sphere | 24.57 | 0.604 | 1.89164 / 31.01 | surface 5 in the patent |
| 7 | sphere | 22.136 | 0.896 | air | surface 6 in the patent |
| 8 | sphere | infinity | 0.100 | air | surface 7 in the patent |
| 9 | sphere | 25.211 | 4.015 | 1.49700 / 81.61 | surface 8 in the patent |
| 10 | sphere | -14.749 | 5.031 | 1.85181 / 29.89 | surface 9 in the patent |
| 11 | sphere | -21.210 | 0.300 | air | surface 10 in the patent |
| 12 | sphere | 58.569 | 3.535 | 1.51664 / 76.06 | surface 11 in the patent |
| 13 | sphere | -19.957 | 0.700 | 1.86543 / 30.47 | surface 12 in the patent |
| 14 | sphere | 26.165 | 1.665 | air | surface 13 in the patent |
| 15 | sphere | 60.267 | 6.013 | 1.84666 / 23.78 | surface 14 in the patent |
| 16 | sphere | -10.788 | 0.700 | 1.81335 / 29.69 | surface 15 in the patent |
| 17 | sphere | 43.287 | 0.300 | air | surface 16 in the patent |
| 18 | sphere | 35.087 | 3.001 | 1.81417 / 46.69 | surface 17 in the patent |
| 19 | sphere | -89.258 | 0.000 | air | surface 18 in the patent |
| 20 | sphere | infinity | d20 | air | surface 19 in the patent |
| 21 | sphere | 25.439 | 5.874 | 1.70913 / 51.84 | surface 20 in the patent |
| 22 | sphere | -82.749 | d22 | air | surface 21 in the patent |
| 23 | sphere | -27.315 | 1.000 | 1.85118 / 41.33 | surface 22 in the patent |
| 24 | sphere | 24.4 | 7.323 | air | surface 23 in the patent |
| 25 | even asphere | -87.146 | 1.661 | 1.53000 / 56.00 | surface 24 in the patent |
| 26 | even asphere | 109.787 | d26 | air | surface 25 in the patent |
| 27 | even asphere | -31.015 | 4.666 | 1.53000 / 56.00 | surface 26 in the patent |
| 28 | even asphere | -20.220 | d28 | air | surface 27 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | 0 | mirror | flat mirror, 45 deg |
| 31 | coordinate break |  | 3.64042 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 29 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -9.346371E-05 | -2.009836E-07 | 1.279564E-09 | 4.677615E-12 | 0 |
| 26 | 0 | -1.098184E-04 | 3.566201E-08 | 3.824728E-10 | -8.487454E-13 | 0 |
| 27 | 0 | -4.067320E-05 | -1.220569E-08 | -2.200349E-09 | 1.035623E-11 | -1.236722E-14 |
| 28 | 0 | -1.118940E-05 | -1.644780E-07 | 6.744822E-10 | -6.081986E-12 | 1.723823E-14 |

| term | surface 33 |
|---|---|
| K | 0 |
| x^2 y^0 | 0.010519028 |
| x^0 y^2 | 0.013721529 |
| x^2 y^1 | -4.52368E-05 |
| x^0 y^3 | 7.13004E-05 |
| x^4 y^0 | -9.27173E-07 |
| x^2 y^2 | -2.87101E-06 |
| x^0 y^4 | 1.23652E-06 |
| x^4 y^1 | -7.59171E-09 |
| x^2 y^3 | -4.69415E-08 |
| x^0 y^5 | 2.45279E-08 |
| x^6 y^0 | 2.50428E-10 |
| x^4 y^2 | 4.82079E-10 |
| x^2 y^4 | -5.09933E-10 |
| x^0 y^6 | 2.46796E-10 |
| x^6 y^1 | 6.17432E-12 |
| x^4 y^3 | 9.73419E-12 |
| x^2 y^5 | -6.47543E-12 |
| x^0 y^7 | -4.30337E-13 |
| x^8 y^0 | -3.54187E-14 |
| x^6 y^2 | 4.84093E-14 |
| x^4 y^4 | 9.10128E-14 |
| x^2 y^6 | -1.45097E-14 |
| x^0 y^8 | -1.69279E-14 |
| x^8 y^1 | -7.00172E-16 |
| x^6 y^3 | 5.88688E-18 |
| x^4 y^5 | 9.5494E-16 |
| x^2 y^7 | 6.9435E-16 |
| x^0 y^9 | 4.22338E-18 |
| x^10 y^0 | 2.25052E-18 |
| x^8 y^2 | -6.34919E-18 |
| x^6 y^4 | 1.51186E-18 |
| x^4 y^6 | 7.09843E-18 |
| x^2 y^8 | 5.51846E-18 |
| x^0 y^10 | 7.010394E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.439 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 31 | 0 | 0 | -45 | 0 | 0 | tilts first |
| 32 | 0 | 88.999 | 97.348 | 0 | 0 | decenter first |
| 34 | 0 | -88.999 | -97.348 | 0 | 0 | tilts first |
| 35 | 0 | y35 | 90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | width of the picture in position 1 over that in position 2: chief rays of the object points (-7, 4) and (7, 4) | positions 1 and 2 | 1.667 |  | 0.03 | printed | heading of the table of the spaces: 80 and 48 inches, doubtful, see the notes |

## Printed but not compared

- The throw ratio, 0.26 in this example: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the corrections below the picture is sharp and rectangular in both positions: the
  spots have an RMS radius of about 1 mm on a picture that is more than 1 m wide.
- Corrected: the radius of surface 6 is 24.57. The patent prints it with two digits only, 2.5E+01.
  This rounding blurs the whole picture evenly, by 7 mm. The value given here is the one that makes
  the picture sharp; both positions ask for the same value, and it rounds to the printed one.
- The radius of surface 23 of the patent is also printed with few digits, 2.44E+01.
- The table says "c line" for the index, but the glasses are the same as in the other examples,
  where it says d line. So d line is used.
- The mirrors and the screen are given in table 9 by their place and angle relative to the last lens
  surface in position 1. They stand still, and the lenses move. The z of the screen is not given; it
  does not matter, since the screen is parallel to z. Each mirror stands between two coordinate
  breaks, and the second one undoes the first.
- Doubtful: the sizes of the picture. The table of the spaces is headed 80 and 48 inches; the text
  about table 9 speaks of 110 and 60 inches for its two screen distances. The numbers give about 80
  and 61 inches, and the picture is sharp in both positions.
- The size of the picture element is not printed. The fields here belong to one of 14 x 8 mm that
  begins at y = 0; with it the picture has a diagonal of 80 inches in position 1.
- US10025173B2 is a continuation with the same tables.
