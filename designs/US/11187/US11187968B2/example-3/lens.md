# Projector lens with a freeform mirror, 15 lenses

- lens: US11187968B2/example-3
- source: US11187968B2
- example: numerical example 3, tables 14 to 19
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, freeform XY polynomial, toroid or cylinder, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- object_field_mm: 9.856 x 6.162
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by Panasonic, from the patent "Image
projection device". 15 lenses make a real image in front of a concave freeform mirror. The mirror
enlarges it, and a flat mirror sends the light through a curved cover plate to the screen. The
freeform mirror is an XY polynomial up to order 10. The picture element lies beside the axis. The
size of the picture and its sharpness far from the axis test every coefficient.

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
- Stop: surface 14, diameter 9.043.
- Fields, object height in mm as (x, y): (0, 1.237), (4.928, 1.237), (0, 4.318), (4.928, 4.318), (0,
  7.399), (4.928, 7.399).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 43, plane.

| position | diagonal of the picture (inch) | d5 | d11 | d24 | d31 | d41 |
|---|---|---|---|---|---|---|
| 1 | 50 | 3.802 | 7.242 | 9.023 | 13.299 | 218.379 |
| 2 | 80 | 3.622 | 7.423 | 9.622 | 12.700 | 369.918 |
| 3 | 100 | 3.556 | 7.489 | 9.782 | 12.541 | 457.250 |

The spaces d change with the size of the picture. Their numbers are those of the row before them in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 11.500 | air | glass block |
| 4 | even asphere | 18.654 | 8.710 | 1.59349 / 67.00 |  |
| 5 | even asphere | -234.636 | d5 | air |  |
| 6 | sphere | 16.558 | 0.700 | 1.95375 / 32.32 |  |
| 7 | sphere | 9.942 | 9.107 | 1.49700 / 81.61 |  |
| 8 | sphere | -17.602 | 0.845 | 1.90366 / 31.31 |  |
| 9 | sphere | 52.918 | 0.593 | air |  |
| 10 | sphere | 30.721 | 4.705 | 1.84666 / 23.78 |  |
| 11 | sphere | -122.453 | d11 | air |  |
| 12 | sphere | -1041.154 | 0.700 | 1.69895 / 30.05 |  |
| 13 | sphere | 117.875 | 0.187 | air |  |
| 14 | sphere | infinity | 3.694 | air | stop |
| 15 | sphere | -142.236 | 6.429 | 1.69895 / 30.05 |  |
| 16 | sphere | -40.484 | 21.565 | air |  |
| 17 | sphere | -15.927 | 0.707 | 1.72000 / 43.90 |  |
| 18 | sphere | -23.327 | 0.208 | air |  |
| 19 | sphere | 39.863 | 3.553 | 1.76182 / 26.61 |  |
| 20 | sphere | 58.936 | 2.697 | air |  |
| 21 | sphere | 60.058 | 6.434 | 1.68893 / 31.16 |  |
| 22 | sphere | -93.684 | 1.517 | air |  |
| 23 | sphere | -50.020 | 1.136 | 1.49700 / 81.61 |  |
| 24 | sphere | -515.019 | d24 | air |  |
| 25 | sphere | 25.789 | 9.764 | 1.71300 / 53.94 |  |
| 26 | sphere | 84.288 | 0.700 | 1.94595 / 17.98 |  |
| 27 | sphere | 41.071 | 9.471 | air |  |
| 28 | even asphere | -47.124 | 3.491 | 1.72825 / 28.32 |  |
| 29 | even asphere | 33.877 | 13.516 | air |  |
| 30 | even asphere | -139.739 | 11.992 | 1.53775 / 74.70 |  |
| 31 | even asphere | -25.313 | d31 | air |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | -53.831 | -29.472 | mirror | freeform mirror, surface 32 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 29.130 | mirror | flat mirror, surface 34 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | toroid | y: infinity, x: -110.000 | 0 | 1.51680 / 64.17 | cover plate, surface 35 in the patent |
| 38 | coordinate break |  | 2.000 |  |  |
| 39 | coordinate break |  | 0 |  |  |
| 40 | toroid | y: infinity, x: -112.000 | 0 | air | cover plate, surface 36 in the patent |
| 41 | coordinate break |  | d41 |  |  |
| 42 | coordinate break |  | 0 |  |  |
| 43 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.11911 | 1.7586E-05 | -6.1241E-08 | -3.7409E-10 | 8.4280E-13 | 1.8394E-14 | -8.2679E-17 | 4.8557E-20 |
| 5 | -100.00000 | 2.5727E-05 | 3.7358E-08 | -1.5158E-09 | 4.1544E-12 | 7.3391E-14 | -5.3758E-16 | 9.7649E-19 |
| 28 | 1.49000 | 5.5464E-06 | -2.6587E-07 | 9.6259E-10 | -1.0211E-12 | -5.0937E-17 | 7.6863E-20 | -1.6635E-22 |
| 29 | 0.03343 | -4.0062E-05 | 3.4773E-08 | -3.3119E-11 | -1.1247E-13 | 2.1517E-16 | 3.6714E-19 | -1.0047E-21 |
| 30 | -100.00000 | -5.9463E-05 | -1.8135E-07 | 1.4903E-09 | -2.5434E-12 | -9.2107E-17 | 4.1431E-19 | 3.6827E-21 |
| 31 | -0.06990 | -1.9718E-05 | -6.3309E-08 | 1.4495E-10 | 1.5352E-13 | -2.0710E-16 | -1.2043E-19 | 3.1127E-22 |

| term | surface 33 |
|---|---|
| K | -0.323338401 |
| x^2 y^0 | -2.28863E-03 |
| x^0 y^2 | 1.80948E-02 |
| x^2 y^1 | 3.37331E-04 |
| x^0 y^3 | -6.50665E-04 |
| x^4 y^0 | 1.38434E-06 |
| x^2 y^2 | -2.61702E-05 |
| x^0 y^4 | 1.73183E-05 |
| x^4 y^1 | -2.36915E-07 |
| x^2 y^3 | 9.73376E-07 |
| x^0 y^5 | -2.04905E-07 |
| x^6 y^0 | -4.62630E-09 |
| x^4 y^2 | 1.66324E-08 |
| x^2 y^4 | -2.34240E-08 |
| x^0 y^6 | 3.46805E-11 |
| x^6 y^1 | 5.21006E-10 |
| x^4 y^3 | -6.80128E-10 |
| x^2 y^5 | 4.69642E-10 |
| x^0 y^7 | 2.32373E-11 |
| x^8 y^0 | 2.35093E-12 |
| x^6 y^2 | -2.33734E-11 |
| x^4 y^4 | 1.55433E-11 |
| x^2 y^6 | -1.02562E-11 |
| x^0 y^8 | -8.26876E-15 |
| x^8 y^1 | -1.64238E-13 |
| x^6 y^3 | 5.33848E-13 |
| x^4 y^5 | -1.82709E-13 |
| x^2 y^7 | 1.60166E-13 |
| x^0 y^9 | -3.31161E-15 |
| x^10 y^0 | 4.93041E-16 |
| x^8 y^2 | 1.95319E-15 |
| x^6 y^4 | -4.98663E-15 |
| x^4 y^6 | 9.04991E-16 |
| x^2 y^8 | -1.10711E-15 |
| x^0 y^10 | 2.16733E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 32 | 0 | -47.487 | 51.967 | 0 | 0 | decenter first |
| 34 | 0 | 45.435 | -21.817 | 0 | 0 | decenter first |
| 36 | 0 | 0 | -30.150 | 0 | 0 | decenter first |
| 38 | 0 | 0 | 30.150 | 0 | 0 | tilts first |
| 39 | 0 | 0 | -30.150 | 0 | 0 | decenter first |
| 41 | 0 | 0 | 30.150 | 0 | 0 | tilts first |
| 42 | 0 | 0 | 29.849 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.318) and (4.928, 4.318), position 1 | 112.85 |  | 1.1 | printed | text before table 14 |
| m3 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.318) and (4.928, 4.318), position 3 | 217.12 |  | 2.2 | printed | text before table 14 |

## Printed but not compared

- Focal lengths of the single lenses and of the groups: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With a round stop of the printed diameter the picture is sharp on the screen, and its size
  agrees with the printed magnification in the last position.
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
- The patent's surface 33 only adds a distance after a mirror. It is included in the thickness
  behind the mirror.
- The patent also lists 36 coefficients of the freeform mirror that are zero. They are left out
  here.
- US10444612B2 prints the same three lenses.
- Corrected: the patent prints the glass 1.69895 / 30.05 at surface 13 (radius 117.875), so the lens
  before it would have no glass. It is moved to surface 12. The focal length of that lens is then
  -151.5; the patent prints -151.46 for L6. As printed, no picture is sharp.
- The expected value `m1` is doubtful: in position 1 the magnification comes out as 111.2, about 2 %
  smaller than printed.
