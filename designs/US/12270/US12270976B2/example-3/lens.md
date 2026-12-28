# Projector lens with a freeform prism, 14 lenses, f/2.5

- lens: US12270976B2/example-3
- source: US12270976B2
- example: example 3, tables 7 to 9
- type: projection lens
- elements: 15
- surfaces: even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 2.5
- half_field_deg: not given
- numerical_aperture: 0.2
- object_field_mm: 14.516 x 9.072
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 14 lenses make a real image in front of or inside a glass prism. The light then
goes through the prism, where it is reflected once, and out to the screen. The two faces that it
passes and the curved mirror are XY polynomials up to order 10. The picture element lies beside the
axis. The size of the picture and its sharpness far from the axis test every coefficient.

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

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 1.3), (7.258, 1.3), (0, 5.836), (7.258, 5.836), (0,
  10.372).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 33, plane.

| position | diagonal of the picture (inch) | d14 | d22 | d24 | d31 |
|---|---|---|---|---|---|
| 1 | 150 | 64.610 | 28.480 | 5.100 | -504.000 |
| 2 | 125 | 64.322 | 28.699 | 5.169 | -367.000 |
| 3 | 100 | 64.149 | 28.704 | 5.337 | -229.700 |

The spaces d change with the size of the picture. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.900 | 1.5168 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 17.103 | air | surface 3 in the patent |
| 3 | even asphere | 23.930 | 11.520 | 1.6580 / 36.87 | surface 4 in the patent |
| 4 | even asphere | 173.550 | 1.250 | air | surface 5 in the patent |
| 5 | sphere | 23.741 | 1.000 | 2.0010 / 29.13 | surface 6 in the patent |
| 6 | sphere | 14.400 | 11.000 | 1.4970 / 81.61 | surface 7 in the patent |
| 7 | sphere | -32.652 | 1.400 | 2.0007 / 25.46 | surface 8 in the patent |
| 8 | sphere | -559.196 | 9.990 | air | surface 9 in the patent |
| 9 | sphere | -312.402 | 1.000 | 2.0010 / 29.13 | surface 10 in the patent |
| 10 | sphere | 34.837 | 4.100 | 1.6180 / 63.39 | surface 11 in the patent |
| 11 | sphere | -70.875 | 20.300 | air | surface 12 in the patent |
| 12 | sphere | infinity | 4.500 | air | surface 13 in the patent |
| 13 | sphere | 827.441 | 3.900 | 1.8081 / 22.76 | stop, surface 14 in the patent |
| 14 | sphere | -51.369 | d14 | air | surface 15 in the patent |
| 15 | sphere | -34.395 | 1.500 | 1.7292 / 54.67 | surface 16 in the patent |
| 16 | sphere | -159.343 | 4.100 | 1.9460 / 17.98 | surface 17 in the patent |
| 17 | sphere | -90.401 | 0.400 | air | surface 18 in the patent |
| 18 | sphere | 60.646 | 10.900 | 1.5481 / 45.82 | surface 19 in the patent |
| 19 | sphere | -118.434 | 0.300 | air | surface 20 in the patent |
| 20 | sphere | 48.595 | 14.480 | 1.4970 / 81.61 | surface 21 in the patent |
| 21 | sphere | -65.058 | 2.000 | 1.9460 / 17.98 | surface 22 in the patent |
| 22 | sphere | 122.588 | d22 | air | surface 23 in the patent |
| 23 | even asphere | 467.714 | 7.980 | 1.9229 / 20.88 | surface 24 in the patent |
| 24 | even asphere | 126.596 | d24 | air | surface 25 in the patent |
| 25 | even asphere | -964.988 | 6.600 | 1.6104 / 57.93 | surface 26 in the patent |
| 26 | even asphere | -178.108 | 9.370 | air | surface 27 in the patent |
| 27 | XY polynomial | 42.265 | -24.290 | 1.5400 / 59.46 | surface 28 in the patent, prism, entry |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | -71.074 | -33.373 | mirror | surface 29 in the patent, prism, reflection |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | 45.666 | d31 | air | surface 30 in the patent, prism, exit |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity |  |  | image, the screen, surface 31 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.7040E-01 | 4.3332E-07 | -5.2299E-09 | 4.0353E-12 | -1.1308E-13 | -1.9308E-16 | 1.5390E-18 | -6.2475E-21 | 0 |
| 4 | 0 | 7.3910E-06 | -1.3721E-08 | -7.4701E-11 | 1.3079E-13 | -2.9973E-16 | -5.4098E-18 | 1.3204E-20 | 0 |
| 23 | 0 | 1.4181E-05 | -1.5031E-08 | 1.6141E-11 | -1.0558E-14 | 1.7820E-18 | 1.9746E-21 | 8.6988E-25 | 0 |
| 24 | -1.9862E+01 | 3.1555E-06 | -5.3284E-09 | 3.4047E-12 | 3.1724E-15 | -6.7184E-18 | 7.3850E-21 | 1.0627E-24 | 0 |
| 25 | 0 | -1.3757E-07 | 1.2908E-09 | 3.3829E-12 | 3.2851E-15 | -4.9206E-19 | -5.4858E-22 | 2.9560E-24 | -7.6209E-28 |
| 26 | 0 | 3.4295E-07 | 1.6866E-09 | 4.6620E-13 | -2.9710E-16 | 3.8858E-18 | 2.3066E-21 | -7.4248E-25 | -7.0748E-27 |

| term | surface 27 | surface 29 | surface 31 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -2.3186E-02 | 3.4878E-03 | -8.0092E-04 |
| x^0 y^2 | -1.6771E-02 | 1.6168E-02 | 3.2245E-04 |
| x^2 y^1 | -2.7465E-04 | -1.5428E-05 | 3.9531E-05 |
| x^0 y^3 | 2.2596E-04 | -2.0327E-04 | 6.7716E-05 |
| x^4 y^0 | 6.2496E-05 | -8.5092E-07 | -2.1511E-08 |
| x^2 y^2 | 1.4612E-05 | -3.9454E-06 | 1.5553E-06 |
| x^0 y^4 | 8.4165E-06 | 3.2555E-06 | 8.2897E-07 |
| x^4 y^1 | 3.0153E-06 | -2.5629E-10 | 8.5673E-09 |
| x^2 y^3 | -1.8219E-06 | 4.8325E-08 | -1.4379E-08 |
| x^0 y^5 | -3.9641E-07 | -2.1893E-08 | 2.2504E-08 |
| x^6 y^0 | -2.4234E-07 | -4.4683E-09 | 1.5191E-10 |
| x^4 y^2 | -3.1772E-07 | 1.9646E-09 | 2.7256E-10 |
| x^2 y^4 | -1.0816E-07 | 2.9316E-10 | 6.3586E-10 |
| x^0 y^6 | -1.9963E-08 | -1.4515E-11 | -9.3526E-10 |
| x^6 y^1 | -1.4582E-08 | 5.8345E-11 | 2.1111E-11 |
| x^4 y^3 | -2.3025E-08 | -6.1514E-11 | 7.2089E-11 |
| x^2 y^5 | 5.7390E-09 | 1.3057E-12 | -2.4001E-12 |
| x^0 y^7 | 9.2275E-10 | 6.4014E-13 | -6.8477E-13 |
| x^8 y^0 | 2.2072E-10 | -4.4499E-12 | 5.8417E-16 |
| x^6 y^2 | -3.6973E-10 | 1.9882E-13 | 2.6514E-14 |
| x^4 y^4 | -7.1561E-10 | 9.6946E-13 | 2.2191E-13 |
| x^2 y^6 | 1.5355E-10 | -3.6367E-13 | -2.0545E-14 |
| x^0 y^8 | 6.7786E-12 | 1.4964E-15 | 8.2991E-14 |
| x^8 y^1 | -9.6096E-13 | 1.0442E-13 | -7.1535E-16 |
| x^6 y^3 | -9.3751E-13 | 2.3303E-14 | -4.0309E-15 |
| x^4 y^5 | 2.3400E-14 | -9.0416E-15 | -3.7781E-15 |
| x^2 y^7 | -2.2620E-14 | 4.4284E-15 | -2.7684E-14 |
| x^0 y^9 | 3.3707E-15 | -2.1678E-17 | 1.2251E-15 |
| x^10 y^0 | 1.7312E-14 | -7.5122E-15 | 1.6482E-17 |
| x^8 y^2 | -1.8995E-13 | 1.4264E-15 | 2.6618E-17 |
| x^6 y^4 | 8.1565E-14 | -5.4659E-16 | -7.0883E-16 |
| x^4 y^6 | -1.9002E-14 | 6.5193E-17 | -3.6114E-16 |
| x^2 y^8 | -1.4307E-15 | -1.5418E-17 | -1.0264E-15 |
| x^0 y^10 | -1.3015E-15 | -3.0468E-20 | 1.4001E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 28 | 0 | -77.3800 | 23.4500 | 0 | 0 | decenter first |
| 30 | 0 | 101.3694 | 13.1500 | 0 | 0 | decenter first |
| 32 | 0 | -388.8645 | -36.6000 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1.3) and (7.258, 1.3), position 1 | 1615 | mm | 32 | printed | table 7: a picture of 150 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The picture is sharp on the screen in all three positions. Its width agrees with the
  printed diagonal within 1%.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The indices at the d line are used here. The patent also gives those at 550 nm.
- US12504680B2 has the same lens as its example 7.
- Example 2 of the patent is left out: with the printed numbers the light does not get through the
  last surface.
- The table of the distances names surface 31, but the distance that changes is that behind surface
  30, as in US12504680B2.
