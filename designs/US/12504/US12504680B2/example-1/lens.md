# Projector lens with a freeform prism, 18 lenses, f/2

- lens: US12504680B2/example-1
- source: US12504680B2
- example: example 1, tables 1 to 4
- type: projection lens
- elements: 19
- surfaces: even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 2
- half_field_deg: not given
- numerical_aperture: 0.25
- object_field_mm: 14.516 x 9.072
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 18 lenses make a real image in front of or inside a glass prism. The light then
goes through the prism, where it is reflected twice, and out to the screen. The two faces that it
passes and the curved mirror are XY polynomials up to order 10. The picture element lies beside the
axis. The size of the picture and its sharpness far from the axis test every coefficient.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- The index is that at 550 nm, the Abbe number that at the d line.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 1.5), (7.258, 1.5), (0, 6.036), (7.258, 6.036), (0,
  10.572).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.000 | 1.51852 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 4.845 | air | surface 3 in the patent |
| 3 | even asphere | 23.640 | 12.201 | 1.69358 / 31.31 | surface 4 in the patent |
| 4 | even asphere | 163.544 | 7.188 | air | surface 5 in the patent |
| 5 | sphere | 22.233 | 1.000 | 2.00898 / 25.46 | surface 6 in the patent |
| 6 | sphere | 14.424 | 8.820 | 1.49830 / 81.61 | surface 7 in the patent |
| 7 | sphere | -30.935 | 0.700 | 2.01080 / 28.27 | surface 8 in the patent |
| 8 | sphere | -1777.925 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 51.743 | 5.290 | 1.59710 / 67.73 | surface 10 in the patent |
| 10 | sphere | -22.989 | 3.247 | 1.72672 / 29.28 | surface 11 in the patent |
| 11 | sphere | 168.845 | 9.618 | air | surface 12 in the patent |
| 12 | sphere | 966.870 | 2.087 | 1.74283 / 32.33 | surface 13 in the patent |
| 13 | sphere | 18.457 | 7.131 | 1.76098 / 27.58 | surface 14 in the patent |
| 14 | sphere | -54.216 | 0.100 | air | surface 15 in the patent |
| 15 | sphere | infinity | 15.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 266.838 | 4.870 | 1.74553 / 28.24 | surface 17 in the patent |
| 17 | sphere | -25.551 | 12.749 | 1.74283 / 32.33 | surface 18 in the patent |
| 18 | sphere | -75.949 | 1.475 | air | surface 19 in the patent |
| 19 | sphere | -33.438 | 1.186 | 1.73704 / 51.51 | surface 20 in the patent |
| 20 | sphere | 150.101 | 5.344 | 1.74114 / 31.99 | surface 21 in the patent |
| 21 | sphere | -75.102 | 17.816 | air | surface 22 in the patent |
| 22 | sphere | 70.603 | 10.705 | 1.45758 / 90.27 | surface 23 in the patent |
| 23 | sphere | -197.269 | 0.609 | air | surface 24 in the patent |
| 24 | sphere | 37.822 | 9.458 | 1.48897 / 70.40 | surface 25 in the patent |
| 25 | sphere | 1951.385 | 2.021 | air | surface 26 in the patent |
| 26 | sphere | -140.596 | 1.616 | 1.76098 / 27.58 | surface 27 in the patent |
| 27 | sphere | 33.775 | 10.236 | 1.48895 / 70.03 | surface 28 in the patent |
| 28 | sphere | -361.326 | 15.628 | air | surface 29 in the patent |
| 29 | even asphere | 244.665 | 5.622 | 1.74641 / 27.71 | surface 30 in the patent |
| 30 | even asphere | 60.187 | 5.022 | air | surface 31 in the patent |
| 31 | even asphere | -2112.796 | 7.275 | 1.56727 / 52.96 | surface 32 in the patent |
| 32 | even asphere | -52.924 | 7.034 | air | surface 33 in the patent |
| 33 | XY polynomial | 20.589 | -25.580 | 1.54190 / 59.46 | surface 34 in the patent, prism, entry |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | -69.352 | -13.027 | mirror | surface 35 in the patent, prism, reflection |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 16.525 | mirror | surface 36 in the patent, prism, reflection |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | -46.274 | 558.771 | air | surface 37 in the patent, prism, exit |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity |  |  | image, the screen, surface 38 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.4882E-01 | -2.7759E-07 | -2.1728E-08 | 1.9017E-11 | -1.2832E-13 | -3.4297E-16 | 1.5056E-18 | -5.1930E-21 |
| 4 | 0 | 9.8198E-06 | -2.7176E-08 | -1.0097E-10 | 1.5850E-13 | -1.9899E-16 | -5.0616E-18 | 1.3672E-20 |
| 29 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 30 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 31 | 0 | -6.6077E-06 | 3.4714E-09 | 1.3479E-11 | 1.7449E-14 | 1.0165E-17 | 9.8031E-21 | 2.2477E-23 |
| 32 | 0 | 6.9971E-06 | 1.5470E-09 | -1.0952E-11 | -2.1705E-14 | 2.3433E-17 | 2.0946E-19 | 0 |

| term | surface 33 | surface 35 | surface 39 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -4.1885E-02 | 2.4475E-03 | 1.2462E-03 |
| x^0 y^2 | -3.5428E-02 | 1.6119E-02 | -9.1446E-05 |
| x^2 y^1 | -3.5262E-04 | -1.3104E-05 | -4.3691E-05 |
| x^0 y^3 | 3.2228E-04 | -1.9989E-04 | -8.0218E-05 |
| x^4 y^0 | 5.6423E-05 | 1.0191E-06 | 9.9763E-08 |
| x^2 y^2 | -1.3435E-05 | -3.6819E-06 | -1.4962E-06 |
| x^0 y^4 | 1.9230E-05 | 3.3060E-06 | -1.2041E-06 |
| x^4 y^1 | 1.8890E-06 | 9.4134E-09 | -1.2846E-08 |
| x^2 y^3 | -3.3514E-06 | 4.6533E-08 | -1.1310E-08 |
| x^0 y^5 | 1.8464E-07 | -2.1638E-08 | -4.0665E-08 |
| x^6 y^0 | -3.9714E-07 | 2.8470E-09 | -4.9033E-11 |
| x^4 y^2 | -7.6403E-07 | 1.7307E-09 | -8.7616E-10 |
| x^2 y^4 | -2.0128E-07 | 2.9834E-10 | -1.2454E-09 |
| x^0 y^6 | -6.0419E-08 | -1.6056E-11 | 7.4300E-10 |
| x^6 y^1 | -4.9115E-08 | 1.4778E-10 | -2.5621E-11 |
| x^4 y^3 | -3.9977E-08 | -7.3244E-11 | -8.6215E-11 |
| x^2 y^5 | 1.1684E-08 | 1.9077E-12 |  |
| x^0 y^7 | 1.4863E-09 | 6.0110E-13 |  |
| x^8 y^0 | 3.8864E-10 | -5.7780E-11 |  |
| x^6 y^2 | -2.9960E-09 | 6.3389E-13 |  |
| x^4 y^4 | -5.6010E-10 | 8.9959E-13 |  |
| x^2 y^6 | 3.0872E-10 | -3.6558E-13 |  |
| x^0 y^8 | 8.8320E-11 | 1.2558E-15 |  |
| x^8 y^1 | 6.9722E-11 | 3.6903E-13 |  |
| x^6 y^3 | -1.5558E-10 | 8.6180E-15 |  |
| x^4 y^5 | 5.2994E-11 | -9.0027E-15 |  |
| x^2 y^7 | -1.0799E-11 | 4.3654E-15 |  |
| x^0 y^9 | -2.9822E-12 | -2.1695E-17 |  |
| x^10 y^0 | 5.1353E-13 | -4.9231E-14 |  |
| x^8 y^2 | 1.5077E-12 | 1.1525E-14 |  |
| x^6 y^4 | -6.5078E-12 | -9.8054E-16 |  |
| x^4 y^6 | -5.9960E-13 | 9.4822E-17 |  |
| x^2 y^8 | -1.6619E-12 | -1.5563E-17 |  |
| x^0 y^10 | -4.4198E-13 | 3.8976E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 34 | 0 | -77.942 | 23.522 | 0 | 0 | decenter first |
| 36 | 0 | 96.437 | -23.522 | 0 | 0 | decenter first |
| 38 | 0 | 15.190 | -36.387 | 0 | 0 | decenter first |
| 40 | 0 | -362.357 | 36.387 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1.5) and (7.258, 1.5) | 1594 | mm | 32 | printed | table 1: a picture of 148 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All points of the picture that were traced are sharp on the screen: most spots have an RMS
  radius of a few mm at most on a picture that is more than 2 m wide.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here. With
  them the prism of example 1 has the shape that the table of the origins (table 4) gives.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The patent calls the index "Nd", but the numbers are those at 550 nm: the block has 1.51852, and
  N-BK7 has 1.5185 at 550 nm. The Abbe number is that at the d line.
