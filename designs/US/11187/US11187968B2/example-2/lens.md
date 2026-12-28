# Projector lens with a freeform mirror, 14 lenses

- lens: US11187968B2/example-2
- source: US11187968B2
- example: numerical example 2, tables 8 to 13
- type: projection lens
- elements: 16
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
projection device". 14 lenses make a real image in front of a concave freeform mirror. The mirror
enlarges it, and a flat mirror sends the light through a curved cover plate to the screen. The
freeform mirror is an XY polynomial up to order 15. The picture element lies beside the axis. The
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
- Stop: surface 12, diameter 9.778.
- Fields, object height in mm as (x, y): (0, 1.233), (4.928, 1.233), (0, 4.314), (4.928, 4.314), (0,
  7.395), (4.928, 7.395).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 41, plane.

| position | diagonal of the picture (inch) | d5 | d11 | d22 | d29 | d39 |
|---|---|---|---|---|---|---|
| 1 | 50 | 3.494 | 12.988 | 4.344 | 12.286 | 239.355 |
| 2 | 80 | 3.363 | 13.119 | 5.096 | 11.535 | 377.930 |
| 3 | 100 | 3.317 | 13.165 | 5.312 | 11.319 | 457.926 |

The spaces d change with the size of the picture. Their numbers are those of the row before them in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 11.706 | air | glass block |
| 4 | even asphere | 18.222 | 8.000 | 1.59349 / 67.00 |  |
| 5 | even asphere | 52516.060 | d5 | air |  |
| 6 | sphere | 16.584 | 0.900 | 1.95375 / 32.32 |  |
| 7 | sphere | 9.520 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -16.480 | 1.500 | 1.90366 / 31.31 |  |
| 9 | sphere | 55.608 | 0.400 | air |  |
| 10 | sphere | 30.315 | 3.500 | 1.84666 / 23.78 |  |
| 11 | sphere | -133.595 | d11 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -133.400 | 3.000 | 1.72825 / 28.32 |  |
| 14 | sphere | -45.067 | 26.215 | air |  |
| 15 | sphere | -14.844 | 0.800 | 1.71300 / 53.94 |  |
| 16 | sphere | -25.738 | 0.300 | air |  |
| 17 | sphere | 38.553 | 4.000 | 1.70154 / 41.15 |  |
| 18 | sphere | 62.660 | 2.749 | air |  |
| 19 | sphere | 53.548 | 6.600 | 1.75211 / 25.05 |  |
| 20 | sphere | -122.013 | 4.464 | air |  |
| 21 | sphere | -48.554 | 1.500 | 1.59349 / 67.00 |  |
| 22 | sphere | -159.561 | d22 | air |  |
| 23 | sphere | 26.757 | 12.500 | 1.72916 / 54.67 |  |
| 24 | sphere | -96.740 | 1.500 | 1.92286 / 20.88 |  |
| 25 | sphere | 48.336 | 7.744 | air |  |
| 26 | even asphere | -53.360 | 4.300 | 1.68893 / 31.07 |  |
| 27 | even asphere | 32.603 | 14.048 | air |  |
| 28 | even asphere | -285.848 | 12.000 | 1.53775 / 74.70 |  |
| 29 | even asphere | -24.449 | d29 | air |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | -52.242 | -41.493 | mirror | freeform mirror, surface 30 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 7.584 | mirror | flat mirror, surface 32 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | toroid | y: infinity, x: -113.000 | 0 | 1.51680 / 64.20 | cover plate, surface 33 in the patent |
| 36 | coordinate break |  | 2.000 |  |  |
| 37 | coordinate break |  | 0 |  |  |
| 38 | toroid | y: infinity, x: -115.000 | 0 | air | cover plate, surface 34 in the patent |
| 39 | coordinate break |  | d39 |  |  |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.06294 | 2.0455E-05 | -4.3767E-08 | -7.2302E-10 | -8.0267E-13 | 2.5214E-14 | 1.0676E-16 | -1.1776E-18 |
| 5 | 100.00000 | 2.3752E-05 | 8.4328E-08 | -2.6662E-09 | 6.1795E-12 | 1.2112E-13 | -7.9574E-16 | 6.3427E-19 |
| 26 | 2.39088 | 2.9453E-06 | -2.6673E-07 | 9.8397E-10 | -1.0393E-12 | -1.6879E-16 | 1.9109E-19 | 6.6748E-22 |
| 27 | 0.39346 | -3.4067E-05 | 3.5932E-08 | -5.0860E-11 | -1.2835E-13 | 2.3411E-16 | 5.7624E-19 | -1.0043E-21 |
| 28 | 99.88494 | -5.2625E-05 | -1.8860E-07 | 1.4665E-09 | -2.5209E-12 | -3.6438E-17 | 4.4936E-19 | 3.7229E-21 |
| 29 | -0.11200 | -2.3049E-05 | -6.2933E-08 | 1.8286E-10 | 7.6061E-14 | -3.6909E-16 | -1.1612E-19 | 9.2240E-22 |

| term | surface 31 |
|---|---|
| K | -0.339472892 |
| x^2 y^0 | -1.68479E-03 |
| x^0 y^2 | 1.81782E-02 |
| x^2 y^1 | 1.88023E-04 |
| x^0 y^3 | -5.97931E-04 |
| x^4 y^0 | 3.28817E-06 |
| x^2 y^2 | -1.03273E-05 |
| x^0 y^4 | 1.49436E-05 |
| x^4 y^1 | -5.81747E-07 |
| x^2 y^3 | 1.24404E-07 |
| x^0 y^5 | -1.61047E-07 |
| x^6 y^0 | -5.44989E-09 |
| x^4 y^2 | 3.97207E-08 |
| x^2 y^4 | -1.64885E-09 |
| x^0 y^6 | 5.43000E-11 |
| x^6 y^1 | 6.91988E-10 |
| x^4 y^3 | -1.35166E-09 |
| x^2 y^5 | 3.16738E-10 |
| x^0 y^7 | 1.46824E-11 |
| x^8 y^0 | 4.41749E-13 |
| x^6 y^2 | -3.56100E-11 |
| x^4 y^4 | 2.35506E-11 |
| x^2 y^6 | -1.49915E-11 |
| x^0 y^8 | -6.48453E-15 |
| x^8 y^1 | 1.26815E-14 |
| x^6 y^3 | 8.35959E-13 |
| x^4 y^5 | -1.99455E-13 |
| x^2 y^7 | 2.68628E-13 |
| x^0 y^9 | -1.23732E-15 |
| x^10 y^0 | -2.21240E-16 |
| x^8 y^2 | 3.98117E-17 |
| x^6 y^4 | -7.74138E-15 |
| x^4 y^6 | 9.51640E-16 |
| x^2 y^8 | -1.82634E-15 |
| x^0 y^10 | 4.47930E-18 |
| x^10 y^1 | -3.97067E-17 |
| x^8 y^3 | 1.41368E-17 |
| x^6 y^5 | -1.18401E-17 |
| x^4 y^7 | 2.38903E-18 |
| x^2 y^9 | -6.51385E-20 |
| x^0 y^11 | 1.03868E-20 |
| x^12 y^0 | 9.33180E-19 |
| x^10 y^2 | -4.17633E-19 |
| x^8 y^4 | 4.11424E-20 |
| x^6 y^6 | -4.55254E-20 |
| x^4 y^8 | -6.65658E-20 |
| x^2 y^10 | 8.37395E-21 |
| x^0 y^12 | 2.32703E-22 |
| x^12 y^1 | -6.52974E-20 |
| x^10 y^3 | 1.45458E-20 |
| x^8 y^5 | -3.68586E-21 |
| x^6 y^7 | 7.34041E-21 |
| x^4 y^9 | -2.36112E-21 |
| x^2 y^11 | 2.96099E-22 |
| x^0 y^13 | 2.62847E-24 |
| x^14 y^0 | 5.01918E-22 |
| x^12 y^2 | 1.26536E-21 |
| x^10 y^4 | -2.76492E-22 |
| x^8 y^6 | 1.86915E-23 |
| x^6 y^8 | 8.62424E-23 |
| x^4 y^10 | -2.28183E-23 |
| x^2 y^12 | 2.00930E-24 |
| x^0 y^14 | 3.24178E-26 |
| x^14 y^1 | -5.18199E-23 |
| x^12 y^3 | 1.02938E-22 |
| x^10 y^5 | -5.78942E-23 |
| x^8 y^7 | 1.54359E-23 |
| x^6 y^9 | -4.52945E-24 |
| x^4 y^11 | 1.08800E-24 |
| x^2 y^13 | -1.45344E-25 |
| x^0 y^15 | -9.03177E-28 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | -46.490 | 51.253 | 0 | 0 | decenter first |
| 32 | 0 | 81.106 | -18.066 | 0 | 0 | decenter first |
| 34 | 0 | 0 | -33.188 | 0 | 0 | decenter first |
| 36 | 0 | 0 | 33.188 | 0 | 0 | tilts first |
| 37 | 0 | 0 | -33.188 | 0 | 0 | decenter first |
| 39 | 0 | 0 | 33.188 | 0 | 0 | tilts first |
| 40 | 0 | 0 | 32.813 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.314) and (4.928, 4.314), position 1 | 113.23 |  | 1.1 | printed | text before table 8 |
| m3 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.314) and (4.928, 4.314), position 3 | 217.59 |  | 2.2 | printed | text before table 8 |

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
- The patent's surface 31 only adds a distance after a mirror. It is included in the thickness
  behind the mirror.
- US10444612B2 prints the same three lenses.
- The expected value `m1` is doubtful: in position 1 the magnification comes out as 110.9, about 2 %
  smaller than printed.
