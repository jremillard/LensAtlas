# Projector lens with a freeform prism, 17 lenses, f/2

- lens: US12663626B2/example-3
- source: US12663626B2
- example: example 3, tables 10 to 12, 22
- type: projection lens
- elements: 18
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
apparatus". First, 17 lenses make a real image in front of or inside a glass prism. The light then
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
- Image: surface 40, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.000 | 1.51680 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 4.840 | air | surface 3 in the patent |
| 3 | even asphere | 22.948 | 8.505 | 1.68894 / 31.31 | surface 4 in the patent |
| 4 | even asphere | 391.208 | 1.342 | air | surface 5 in the patent |
| 5 | sphere | 22.594 | 1.000 | 2.00069 / 25.46 | surface 6 in the patent |
| 6 | sphere | 13.564 | 8.328 | 1.49700 / 81.61 | surface 7 in the patent |
| 7 | sphere | -36.620 | 1.000 | 2.00330 / 28.27 | surface 8 in the patent |
| 8 | sphere | -417.749 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 57.862 | 4.653 | 1.59522 / 67.73 | surface 10 in the patent |
| 10 | sphere | -24.851 | 1.000 | 1.72151 / 29.28 | surface 11 in the patent |
| 11 | sphere | 184.398 | 11.846 | air | surface 12 in the patent |
| 12 | sphere | 685.282 | 1.000 | 1.73800 / 32.33 | surface 13 in the patent |
| 13 | sphere | 15.942 | 5.558 | 1.75520 / 27.58 | surface 14 in the patent |
| 14 | sphere | -52.749 | 1.889 | air | surface 15 in the patent |
| 15 | sphere | infinity | 15.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 161.040 | 3.297 | 1.76182 / 26.62 | surface 17 in the patent |
| 17 | sphere | -67.676 | 0.793 | air | surface 18 in the patent |
| 18 | sphere | -31.407 | 1.000 | 1.73400 / 51.51 | surface 19 in the patent |
| 19 | sphere | -89.793 | 3.072 | 1.73627 / 31.99 | surface 20 in the patent |
| 20 | sphere | -71.226 | 0.927 | air | surface 21 in the patent |
| 21 | sphere | 58.700 | 3.844 | 1.45650 / 90.27 | surface 22 in the patent |
| 22 | sphere | -179.295 | 0.300 | air | surface 23 in the patent |
| 23 | sphere | 30.654 | 7.711 | 1.48749 / 70.40 | surface 24 in the patent |
| 24 | sphere | -3445.486 | 1.465 | air | surface 25 in the patent |
| 25 | sphere | -101.454 | 1.000 | 1.75520 / 27.58 | surface 26 in the patent |
| 26 | sphere | 28.374 | 5.558 | 1.48746 / 70.03 | surface 27 in the patent |
| 27 | sphere | -136.667 | 14.446 | air | surface 28 in the patent |
| 28 | even asphere | -341.978 | 1.000 | 1.74077 / 27.71 | surface 29 in the patent |
| 29 | even asphere | 36.136 | 1.559 | air | surface 30 in the patent |
| 30 | even asphere | -1198.817 | 5.409 | 1.56500 / 52.96 | surface 31 in the patent |
| 31 | even asphere | -56.840 | 3.105 | air | surface 32 in the patent |
| 32 | XY polynomial | 20.232 | -34.787 | 1.72903 / 54.04 | surface 33 in the patent, prism, entry |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | -69.907 | -6.370 | mirror | surface 34 in the patent, prism, reflection |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | infinity | 15.174 | mirror | surface 35 in the patent, prism, reflection |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | -37.188 | 681.980 | air | surface 36 in the patent, prism, exit |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | infinity |  |  | image, the screen, surface 37 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.5728E-01 | 3.0011E-06 | -2.4045E-08 | -1.9974E-11 | -2.7805E-13 | -7.1681E-16 | 5.2194E-21 | -2.5559E-20 |
| 4 | 0 | 1.5540E-05 | -3.0723E-08 | -1.4984E-10 | -1.1523E-13 | -1.6886E-15 | -1.0260E-17 | 4.1352E-20 |
| 28 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 29 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 30 | 0 | 1.3990E-05 | 2.4480E-08 | -9.8399E-12 | -5.7657E-14 | -2.7626E-16 | -1.9696E-19 | 1.2294E-20 |
| 31 | 0 | -5.5384E-06 | -7.4670E-09 | -4.2993E-12 | -1.2550E-13 | 4.8632E-17 | 4.9004E-18 | 0 |

| term | surface 32 | surface 34 | surface 38 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -3.0639E-02 | -1.5670E-02 | 7.4727E-04 |
| x^0 y^2 | -2.7283E-02 | 1.5932E-02 | 4.8806E-04 |
| x^2 y^1 | 2.1889E-05 | 1.9318E-04 | -1.5422E-05 |
| x^0 y^3 | 4.3959E-04 | -1.9841E-04 | -4.7187E-05 |
| x^4 y^0 | 2.6965E-05 | 6.8456E-06 | 1.3006E-07 |
| x^2 y^2 | 3.9412E-06 | -2.1721E-06 | -1.4185E-06 |
| x^0 y^4 | 4.0540E-05 | 3.3195E-06 | -2.1598E-06 |
| x^4 y^1 | -3.2511E-06 | 7.0019E-09 | 1.5037E-08 |
| x^2 y^3 | -5.2247E-06 | 4.9546E-08 | -5.4583E-08 |
| x^0 y^5 | 7.2351E-07 | -2.1519E-08 | -6.9915E-08 |
| x^6 y^0 | -3.6980E-07 | 1.9570E-08 | 5.3641E-11 |
| x^4 y^2 | -1.4521E-06 | 1.0133E-09 | -1.9957E-09 |
| x^2 y^4 | -5.5961E-07 | 1.6207E-10 | -1.8988E-09 |
| x^0 y^6 | -1.5931E-07 | -1.5344E-11 | 1.4027E-09 |
| x^6 y^1 | -4.7809E-08 | 2.1030E-10 | -8.8443E-11 |
| x^4 y^3 | -6.4495E-08 | -8.4359E-11 | -1.6165E-10 |
| x^2 y^5 | 4.0857E-08 | 3.4417E-13 |  |
| x^0 y^7 | 6.2263E-09 | 6.0321E-13 |  |
| x^8 y^0 | -3.0065E-10 | -9.8865E-11 |  |
| x^6 y^2 | -1.0158E-08 | -6.8089E-14 |  |
| x^4 y^4 | -1.1916E-09 | 8.1211E-13 |  |
| x^2 y^6 | 2.0653E-10 | -3.7195E-13 |  |
| x^0 y^8 | 5.2047E-11 | 1.3433E-15 |  |
| x^8 y^1 | 2.3424E-11 | 5.7753E-13 |  |
| x^6 y^3 | -4.6526E-10 | -6.3444E-15 |  |
| x^4 y^5 | 1.7475E-10 | -8.9354E-15 |  |
| x^2 y^7 | -1.2141E-10 | 4.3972E-15 |  |
| x^0 y^9 | -1.2567E-11 | -2.1379E-17 |  |
| x^10 y^0 | 2.8259E-12 | -1.8428E-13 |  |
| x^8 y^2 | 2.1097E-11 | 2.4381E-14 |  |
| x^6 y^4 | 1.8845E-12 | -1.2953E-15 |  |
| x^4 y^6 | 9.5438E-12 | 1.1825E-16 |  |
| x^2 y^8 | -4.7809E-13 | -1.4723E-17 |  |
| x^0 y^10 | 1.9009E-13 | 2.3904E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 33 | 0 | -78.288 | 24.963 | 0 | 0 | decenter first |
| 35 | 0 | 96.065 | -24.963 | 0 | 0 | decenter first |
| 37 | 0 | 13.248 | -39.423 | 0 | 0 | decenter first |
| 39 | 0 | -244.1 | 39.423 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.524) and (7.258, 4.524) | 186.52 |  | 3.7 | printed | table 22 |
| my | magnification in y: distance on the screen between the chief rays of two object points, over their distance | object points (0, 1.5) and (0, 10.572) | 186.46 |  | 3.7 | printed | table 22 |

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
- Corrected: the patent prints 0.000 as the shift and the tilt of the screen (surface 37). In the
  examples 1, 5 and 7 of US12504680B2, a patent of the same kind, the tilts add up to zero there, so
  that the screen is parallel to the picture element. With this tilt the picture is a rectangle. The
  y shift of the screen, -244.1, is not printed. It was chosen so that the magnification in x is the
  printed one. The picture is then sharpest within a few percent of this distance, and its edge lies
  near y = 0.
- So the expected value `mx` is no independent test; `my` is one.
- Examples 5 and 6 of the patent are left out: with the printed numbers of example 5 no screen has a
  sharp picture, and the coefficients of example 6 are rounded to six decimals.
