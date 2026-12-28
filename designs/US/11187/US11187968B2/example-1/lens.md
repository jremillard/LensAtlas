# Projector lens with a freeform mirror, 14 lenses

- lens: US11187968B2/example-1
- source: US11187968B2
- example: numerical example 1, tables 2 to 7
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
- Stop: surface 12, diameter 9.964.
- Fields, object height in mm as (x, y): (0, 1.23), (4.928, 1.23), (0, 4.311), (4.928, 4.311), (0,
  7.392), (4.928, 7.392).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 41, plane.

| position | diagonal of the picture (inch) | d5 | d11 | d22 | d29 | d39 |
|---|---|---|---|---|---|---|
| 1 | 50 | 2.953 | 13.511 | 6.163 | 10.987 | 239.141 |
| 2 | 80 | 2.826 | 13.638 | 6.850 | 10.300 | 377.779 |
| 3 | 100 | 2.787 | 13.677 | 7.050 | 10.100 | 457.905 |

The spaces d change with the size of the picture. Their numbers are those of the row before them in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.000 | air |  |
| 2 | sphere | infinity | 15.000 | 1.51680 / 64.20 | glass block |
| 3 | sphere | infinity | 12.389 | air | glass block |
| 4 | even asphere | 18.143 | 8.000 | 1.59349 / 67.00 |  |
| 5 | even asphere | 1071.887 | d5 | air |  |
| 6 | sphere | 16.711 | 0.900 | 1.95375 / 32.32 |  |
| 7 | sphere | 9.455 | 7.600 | 1.49700 / 81.61 |  |
| 8 | sphere | -16.609 | 1.500 | 1.90366 / 31.31 |  |
| 9 | sphere | 54.556 | 0.419 | air |  |
| 10 | sphere | 30.215 | 3.500 | 1.84666 / 23.78 |  |
| 11 | sphere | -134.074 | d11 | air |  |
| 12 | sphere | infinity | 1.000 | air | stop |
| 13 | sphere | -141.786 | 3.000 | 1.72825 / 28.32 |  |
| 14 | sphere | -44.735 | 25.696 | air |  |
| 15 | sphere | -14.911 | 0.800 | 1.71300 / 53.94 |  |
| 16 | sphere | -26.716 | 0.300 | air |  |
| 17 | sphere | 38.576 | 4.000 | 1.70154 / 41.15 |  |
| 18 | sphere | 61.536 | 1.788 | air |  |
| 19 | sphere | 53.406 | 6.600 | 1.75211 / 25.05 |  |
| 20 | sphere | -112.460 | 3.966 | air |  |
| 21 | sphere | -47.828 | 1.500 | 1.59349 / 67.00 |  |
| 22 | sphere | -174.726 | d22 | air |  |
| 23 | sphere | 26.615 | 13.000 | 1.72916 / 54.67 |  |
| 24 | sphere | -84.826 | 1.500 | 1.92286 / 20.88 |  |
| 25 | sphere | 50.147 | 7.220 | air |  |
| 26 | even asphere | -56.182 | 4.200 | 1.68893 / 31.07 |  |
| 27 | even asphere | 32.777 | 14.813 | air |  |
| 28 | even asphere | -341.331 | 12.000 | 1.53775 / 74.70 |  |
| 29 | even asphere | -24.581 | d29 | air |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | -50.193 | -41.380 | mirror | freeform mirror, surface 30 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 6.560 | mirror | flat mirror, surface 32 in the patent |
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
| 4 | -0.04170 | 2.3514E-05 | -7.7306E-08 | -4.9027E-10 | -7.9495E-13 | 1.8289E-14 | 3.4998E-17 | -5.4231E-19 |
| 5 | 0 | 2.4582E-05 | 8.2842E-08 | -2.8535E-09 | 6.7999E-12 | 1.2796E-13 | -9.4584E-16 | 1.6552E-18 |
| 26 | 3.27897 | 2.6382E-06 | -2.7334E-07 | 9.8427E-10 | -1.0277E-12 | -7.9603E-17 | 4.8660E-19 | -4.1088E-22 |
| 27 | 0.47070 | -3.4014E-05 | 3.2338E-08 | -5.9025E-11 | -1.1384E-13 | 2.7126E-16 | 5.5053E-19 | -9.6601E-22 |
| 28 | 99.96900 | -5.0467E-05 | -1.9327E-07 | 1.4604E-09 | -2.5041E-12 | 2.4112E-17 | 5.1603E-19 | 3.4709E-21 |
| 29 | -0.09921 | -2.2030E-05 | -6.4774E-08 | 1.9181E-10 | 7.8913E-14 | -3.7685E-16 | -1.2712E-19 | 9.1484E-22 |

| term | surface 31 |
|---|---|
| K | -0.403199863 |
| x^2 y^0 | -1.31862E-03 |
| x^0 y^2 | 1.88251E-02 |
| x^2 y^1 | 1.84263E-04 |
| x^0 y^3 | -6.09179E-04 |
| x^4 y^0 | 4.19506E-06 |
| x^2 y^2 | -9.79777E-06 |
| x^0 y^4 | 1.49872E-05 |
| x^4 y^1 | -7.94402E-07 |
| x^2 y^3 | 5.26153E-08 |
| x^0 y^5 | -1.50240E-07 |
| x^6 y^0 | -2.42504E-09 |
| x^4 y^2 | 6.80124E-08 |
| x^2 y^4 | 3.82936E-09 |
| x^0 y^6 | -9.09269E-11 |
| x^6 y^1 | -5.59445E-10 |
| x^4 y^3 | -2.82875E-09 |
| x^2 y^5 | 1.71428E-10 |
| x^0 y^7 | 9.87541E-12 |
| x^8 y^0 | 1.30229E-11 |
| x^6 y^2 | 4.87074E-11 |
| x^4 y^4 | 4.24071E-11 |
| x^2 y^6 | -1.47586E-11 |
| x^0 y^8 | 1.72149E-14 |
| x^8 y^1 | 5.54630E-13 |
| x^6 y^3 | -1.56941E-12 |
| x^4 y^5 | 4.76512E-13 |
| x^2 y^7 | 2.67145E-13 |
| x^0 y^9 | 1.02923E-15 |
| x^10 y^0 | -5.04121E-14 |
| x^8 y^2 | 1.94831E-14 |
| x^6 y^4 | 4.80831E-15 |
| x^4 y^6 | -9.97033E-15 |
| x^2 y^8 | -7.04488E-16 |
| x^0 y^10 | 2.75018E-17 |
| x^10 y^1 | -1.81743E-15 |
| x^8 y^3 | -2.55302E-15 |
| x^6 y^5 | 1.35471E-15 |
| x^4 y^7 | -4.91298E-16 |
| x^2 y^9 | 2.70828E-17 |
| x^0 y^11 | -7.29563E-19 |
| x^12 y^0 | 1.58722E-16 |
| x^10 y^2 | 8.81432E-17 |
| x^8 y^4 | 8.60305E-18 |
| x^6 y^6 | -2.24810E-17 |
| x^4 y^8 | 7.08458E-18 |
| x^2 y^10 | -1.18694E-18 |
| x^0 y^12 | -1.75144E-20 |
| x^12 y^1 | -6.84567E-18 |
| x^10 y^3 | 4.10754E-18 |
| x^8 y^5 | 6.51245E-19 |
| x^6 y^7 | -4.86385E-19 |
| x^4 y^9 | 2.79283E-19 |
| x^2 y^11 | -1.51013E-20 |
| x^0 y^13 | 1.45912E-22 |
| x^14 y^0 | -4.90231E-20 |
| x^12 y^2 | 8.13046E-20 |
| x^10 y^4 | -1.60892E-19 |
| x^8 y^6 | 1.24813E-20 |
| x^6 y^8 | 1.33666E-20 |
| x^4 y^10 | -7.13494E-21 |
| x^2 y^12 | 7.56101E-22 |
| x^0 y^14 | 6.63380E-24 |
| x^14 y^1 | 1.36470E-21 |
| x^12 y^3 | -3.78806E-22 |
| x^10 y^5 | 1.34835E-21 |
| x^8 y^7 | -2.80183E-22 |
| x^6 y^9 | -7.44194E-23 |
| x^4 y^11 | 4.52702E-23 |
| x^2 y^13 | -6.08254E-24 |
| x^0 y^15 | -7.07601E-26 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | -46.500 | 51.300 | 0 | 0 | decenter first |
| 32 | 0 | 81.106 | -18.100 | 0 | 0 | decenter first |
| 34 | 0 | 0 | -33.200 | 0 | 0 | decenter first |
| 36 | 0 | 0 | 33.200 | 0 | 0 | tilts first |
| 37 | 0 | 0 | -33.200 | 0 | 0 | decenter first |
| 39 | 0 | 0 | 33.200 | 0 | 0 | tilts first |
| 40 | 0 | 0 | 32.800 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.311) and (4.928, 4.311), position 1 | 111.79 |  | 1.1 | printed | text before table 2 |
| m3 | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.311) and (4.928, 4.311), position 3 | 217.09 |  | 2.2 | printed | text before table 2 |

## Printed but not compared

- Focal lengths of the single lenses and of the groups: see [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With a round stop of the printed diameter the picture is sharp on the screen, and its size
  agrees with the printed magnification in the first and the last position.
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
