# Projector lens with a freeform prism, 18 lenses, f/2

- lens: US12663626B2/example-2
- source: US12663626B2
- example: example 2, tables 7 to 9, 22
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
- Stop: surface 15.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 1.5), (7.258, 1.5), (0, 6.036), (7.258, 6.036), (0,
  10.572).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.000 | 1.51680 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 4.522 | air | surface 3 in the patent |
| 3 | even asphere | 23.162 | 8.992 | 1.68894 / 31.31 | surface 4 in the patent |
| 4 | even asphere | 314.515 | 1.446 | air | surface 5 in the patent |
| 5 | sphere | 22.616 | 1.000 | 2.00069 / 25.46 | surface 6 in the patent |
| 6 | sphere | 13.642 | 9.000 | 1.49700 / 81.61 | surface 7 in the patent |
| 7 | sphere | -35.426 | 1.000 | 2.00330 / 28.27 | surface 8 in the patent |
| 8 | sphere | -478.341 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 56.414 | 4.622 | 1.59522 / 67.73 | surface 10 in the patent |
| 10 | sphere | -25.392 | 1.000 | 1.72151 / 29.28 | surface 11 in the patent |
| 11 | sphere | 185.963 | 12.929 | air | surface 12 in the patent |
| 12 | sphere | 636.999 | 1.000 | 1.73800 / 32.33 | surface 13 in the patent |
| 13 | sphere | 16.576 | 5.702 | 1.75520 / 27.58 | surface 14 in the patent |
| 14 | sphere | -52.430 | 1.876 | air | surface 15 in the patent |
| 15 | sphere | infinity | 15.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 172.149 | 3.489 | 1.74000 / 28.24 | surface 17 in the patent |
| 17 | sphere | -97.915 | 1.000 | 1.73800 / 32.33 | surface 18 in the patent |
| 18 | sphere | -68.369 | 0.882 | air | surface 19 in the patent |
| 19 | sphere | -31.946 | 1.000 | 1.73400 / 51.51 | surface 20 in the patent |
| 20 | sphere | -129.261 | 3.333 | 1.73627 / 31.99 | surface 21 in the patent |
| 21 | sphere | -71.153 | 0.614 | air | surface 22 in the patent |
| 22 | sphere | 60.702 | 3.971 | 1.45650 / 90.27 | surface 23 in the patent |
| 23 | sphere | -176.011 | 0.323 | air | surface 24 in the patent |
| 24 | sphere | 32.034 | 8.315 | 1.48749 / 70.40 | surface 25 in the patent |
| 25 | sphere | -4001.649 | 1.746 | air | surface 26 in the patent |
| 26 | sphere | -108.973 | 1.000 | 1.75520 / 27.58 | surface 27 in the patent |
| 27 | sphere | 28.751 | 5.672 | 1.48746 / 70.03 | surface 28 in the patent |
| 28 | sphere | -151.996 | 15.084 | air | surface 29 in the patent |
| 29 | even asphere | -290.279 | 1.000 | 1.74077 / 27.71 | surface 30 in the patent |
| 30 | even asphere | 38.064 | 2.023 | air | surface 31 in the patent |
| 31 | even asphere | -313.142 | 5.166 | 1.56500 / 52.96 | surface 32 in the patent |
| 32 | even asphere | -50.150 | 3.812 | air | surface 33 in the patent |
| 33 | XY polynomial | 20.155 | -33.072 | 1.67790 / 55.52 | surface 34 in the patent, prism, entry |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | -69.880 | -7.399 | mirror | surface 35 in the patent, prism, reflection |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 15.210 | mirror | surface 36 in the patent, prism, reflection |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | -38.025 | 682.649 | air | surface 37 in the patent, prism, exit |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity |  |  | image, the screen, surface 38 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.7791E-01 | 2.6097E-06 | -2.3908E-08 | -1.1905E-11 | -2.4853E-13 | -6.9256E-16 | 9.9292E-20 | -1.8533E-20 |
| 4 | 0 | 1.4726E-05 | -2.9283E-08 | -1.4546E-10 | -1.0120E-13 | -1.4607E-15 | -8.6557E-18 | 3.6730E-20 |
| 29 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 30 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 31 | 0 | 8.7239E-06 | 1.7903E-08 | -6.1912E-12 | -4.9360E-15 | 4.5010E-17 | 5.6635E-19 | 5.8330E-21 |
| 32 | 0 | -3.6616E-06 | -5.8965E-09 | 7.0213E-12 | -2.0643E-14 | 2.6007E-16 | 3.2594E-18 | 0 |

| term | surface 33 | surface 35 | surface 39 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -3.1074E-02 | -1.3379E-02 | 8.0844E-04 |
| x^0 y^2 | -2.7468E-02 | 1.5959E-02 | 5.5136E-04 |
| x^2 y^1 | -3.5675E-05 | 1.6781E-04 | -1.7175E-05 |
| x^0 y^3 | 4.0866E-04 | -1.9835E-04 | -4.9579E-05 |
| x^4 y^0 | 3.2096E-05 | 5.5452E-06 | 1.7396E-07 |
| x^2 y^2 | 1.5544E-06 | -2.3045E-06 | -1.5045E-06 |
| x^0 y^4 | 3.6285E-05 | 3.3180E-06 | -2.2174E-06 |
| x^4 y^1 | -2.1384E-06 | 1.6279E-08 | 1.2552E-08 |
| x^2 y^3 | -4.6877E-06 | 4.9595E-08 | -4.5893E-08 |
| x^0 y^5 | 5.8743E-07 | -2.1550E-08 | -6.4626E-08 |
| x^6 y^0 | -3.6895E-07 | 8.3415E-09 | 1.3826E-11 |
| x^4 y^2 | -1.2019E-06 | 1.2352E-09 | -1.7751E-09 |
| x^2 y^4 | -4.3453E-07 | 1.6514E-10 | -1.6048E-09 |
| x^0 y^6 | -1.3510E-07 | -1.5755E-11 | 1.5868E-09 |
| x^6 y^1 | -4.1522E-08 | 1.8154E-10 | -8.1852E-11 |
| x^4 y^3 | -5.6670E-08 | -8.1945E-11 | -1.5471E-10 |
| x^2 y^5 | 3.1207E-08 | 4.5566E-13 |  |
| x^0 y^7 | 4.9203E-09 | 5.9943E-13 |  |
| x^8 y^0 | 5.0703E-11 | -7.6227E-11 |  |
| x^6 y^2 | -8.1597E-09 | 3.0850E-13 |  |
| x^4 y^4 | -9.5143E-10 | 8.2195E-13 |  |
| x^2 y^6 | 3.4372E-11 | -3.7132E-13 |  |
| x^0 y^8 | 8.0819E-11 | 1.3291E-15 |  |
| x^8 y^1 | 1.5717E-11 | 5.0725E-13 |  |
| x^6 y^3 | -3.0806E-10 | 3.5278E-15 |  |
| x^4 y^5 | 1.2781E-10 | -9.2294E-15 |  |
| x^2 y^7 | -6.9558E-11 | 4.3969E-15 |  |
| x^0 y^9 | -1.1092E-11 | -2.1396E-17 |  |
| x^10 y^0 | 1.3911E-12 | -1.3494E-13 |  |
| x^8 y^2 | 1.6526E-11 | 1.8962E-14 |  |
| x^6 y^4 | 3.0969E-12 | -1.1434E-15 |  |
| x^4 y^6 | 5.6318E-12 | 1.1328E-16 |  |
| x^2 y^8 | 8.3740E-13 | -1.4644E-17 |  |
| x^0 y^10 | -2.8513E-14 | 2.7964E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 34 | 0 | -78.251 | 24.738 | 0 | 0 | decenter first |
| 36 | 0 | 95.546 | -24.738 | 0 | 0 | decenter first |
| 38 | 0 | 13.485 | -38.834 | 0 | 0 | decenter first |
| 40 | 0 | -238.4 | 38.834 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.524) and (7.258, 4.524) | 186.52 |  | 3.7 | printed | table 22 |
| my | magnification in y: distance on the screen between the chief rays of two object points, over their distance | object points (0, 1.5) and (0, 10.572) | 186.47 |  | 3.7 | printed | table 22 |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All points of the picture that were traced are sharp on the screen: most spots have an RMS
  radius of a few mm at most on a picture that is more than 2 m wide.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- Corrected: the patent prints 0.000 as the shift and the tilt of the screen (surface 38). In the
  examples 1, 5 and 7 of US12504680B2, a patent of the same kind, the tilts add up to zero there, so
  that the screen is parallel to the picture element. With this tilt the picture is a rectangle. The
  y shift of the screen, -238.4, is not printed. It was chosen so that the magnification in x is the
  printed one. The picture is then sharpest within a few percent of this distance, and its edge lies
  near y = 0.
- So the expected value `mx` is no independent test; `my` is one.
- Examples 5 and 6 of the patent are left out: with the printed numbers of example 5 no screen has a
  sharp picture, and the coefficients of example 6 are rounded to six decimals.
