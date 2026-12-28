# Projector lens with a freeform prism, 18 lenses, f/2

- lens: US12663626B2/example-1
- source: US12663626B2
- example: example 1, tables 4 to 6, 22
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
| 2 | sphere | infinity | 3.986 | air | surface 3 in the patent |
| 3 | even asphere | 23.429 | 9.532 | 1.68894 / 31.31 | surface 4 in the patent |
| 4 | even asphere | 233.836 | 2.542 | air | surface 5 in the patent |
| 5 | sphere | 22.548 | 1.000 | 2.00069 / 25.46 | surface 6 in the patent |
| 6 | sphere | 13.809 | 7.836 | 1.49700 / 81.61 | surface 7 in the patent |
| 7 | sphere | -33.430 | 1.000 | 2.00330 / 28.27 | surface 8 in the patent |
| 8 | sphere | -595.097 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 53.187 | 4.651 | 1.59522 / 67.73 | surface 10 in the patent |
| 10 | sphere | -23.565 | 1.000 | 1.72151 / 29.28 | surface 11 in the patent |
| 11 | sphere | 187.882 | 12.170 | air | surface 12 in the patent |
| 12 | sphere | 652.312 | 1.000 | 1.73800 / 32.33 | surface 13 in the patent |
| 13 | sphere | 17.149 | 5.768 | 1.75520 / 27.58 | surface 14 in the patent |
| 14 | sphere | -52.316 | 2.251 | air | surface 15 in the patent |
| 15 | sphere | infinity | 15.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 193.701 | 3.685 | 1.74000 / 28.24 | surface 17 in the patent |
| 17 | sphere | -45.874 | 1.000 | 1.73800 / 32.33 | surface 18 in the patent |
| 18 | sphere | -69.815 | 0.859 | air | surface 19 in the patent |
| 19 | sphere | -32.491 | 1.000 | 1.73400 / 51.51 | surface 20 in the patent |
| 20 | sphere | -130.459 | 2.895 | 1.73627 / 31.99 | surface 21 in the patent |
| 21 | sphere | -71.616 | 6.887 | air | surface 22 in the patent |
| 22 | sphere | 63.992 | 4.392 | 1.45650 / 90.27 | surface 23 in the patent |
| 23 | sphere | -178.632 | 0.300 | air | surface 24 in the patent |
| 24 | sphere | 34.078 | 8.993 | 1.48749 / 70.40 | surface 25 in the patent |
| 25 | sphere | -13596.886 | 2.059 | air | surface 26 in the patent |
| 26 | sphere | -123.658 | 0.720 | 1.75520 / 27.58 | surface 27 in the patent |
| 27 | sphere | 31.028 | 6.241 | 1.48746 / 70.03 | surface 28 in the patent |
| 28 | sphere | -190.060 | 16.079 | air | surface 29 in the patent |
| 29 | even asphere | 3300.578 | 2.845 | 1.74077 / 27.71 | surface 30 in the patent |
| 30 | even asphere | 44.202 | 2.724 | air | surface 31 in the patent |
| 31 | even asphere | -159.391 | 4.634 | 1.56500 / 52.96 | surface 32 in the patent |
| 32 | even asphere | -47.411 | 5.083 | air | surface 33 in the patent |
| 33 | XY polynomial | 20.536 | -30.277 | 1.60311 / 60.69 | surface 34 in the patent, prism, entry |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | -69.880 | -10.694 | mirror | surface 35 in the patent, prism, reflection |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 15.557 | mirror | surface 36 in the patent, prism, reflection |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | -40.986 | 683.383 | air | surface 37 in the patent, prism, exit |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity |  |  | image, the screen, surface 38 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.2956E-01 | 1.8057E-06 | -2.5431E-08 | -1.2434E-11 | -2.3668E-13 | -6.8695E-16 | 3.2787E-20 | -1.2864E-20 |
| 4 | 0 | 1.2454E-05 | -3.1318E-08 | -1.5061E-10 | -1.0124E-13 | -1.1432E-15 | -6.6323E-18 | 3.1376E-20 |
| 29 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 30 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 31 | 0 | -2.1382E-06 | 9.1860E-09 | 1.3578E-11 | -1.3152E-15 | -2.6288E-17 | 1.3841E-19 | 2.2155E-21 |
| 32 | 0 | 1.1988E-06 | -6.3093E-09 | -1.9175E-11 | -1.3317E-14 | 2.3430E-16 | 1.0561E-18 | 0 |

| term | surface 33 | surface 35 | surface 39 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -3.4796E-02 | -5.4004E-03 | 1.0133E-03 |
| x^0 y^2 | -3.0522E-02 | 1.6023E-02 | 8.5020E-05 |
| x^2 y^1 | -3.1653E-04 | 7.5233E-05 | -3.7256E-05 |
| x^0 y^3 | 2.2439E-04 | -1.9904E-04 | -8.3867E-05 |
| x^4 y^0 | 5.1993E-05 | 3.0278E-06 | 2.8350E-07 |
| x^2 y^2 | -1.2038E-05 | -2.9397E-06 | -2.1315E-06 |
| x^0 y^4 | 2.8998E-05 | 3.3109E-06 | -2.2169E-06 |
| x^4 y^1 | 3.2902E-07 | 1.3482E-08 | -2.2871E-08 |
| x^2 y^3 | -3.9716E-06 | 4.8228E-08 | -2.5767E-08 |
| x^0 y^5 | 6.2631E-07 | -2.1643E-08 | -3.0249E-08 |
| x^6 y^0 | -5.0956E-07 | 1.4407E-09 | -2.0853E-10 |
| x^4 y^2 | -9.4371E-07 | 1.5874E-09 | -1.1272E-09 |
| x^2 y^4 | -3.1377E-07 | 2.1766E-10 | -4.6997E-10 |
| x^0 y^6 | -1.1249E-07 | -1.6692E-11 | 1.7185E-09 |
| x^6 y^1 | -3.5123E-08 | 1.5417E-10 | -4.6412E-11 |
| x^4 y^3 | -4.7616E-08 | -7.6281E-11 | -1.2335E-10 |
| x^2 y^5 | 2.2263E-08 | 1.2362E-12 |  |
| x^0 y^7 | 3.4875E-09 | 5.9716E-13 |  |
| x^8 y^0 | 1.1478E-09 | -6.6514E-11 |  |
| x^6 y^2 | -4.8994E-09 | 6.5414E-13 |  |
| x^4 y^4 | -1.0056E-09 | 8.6244E-13 |  |
| x^2 y^6 | 9.5861E-11 | -3.6688E-13 |  |
| x^0 y^8 | 9.2334E-11 | 1.2127E-15 |  |
| x^8 y^1 | -1.1953E-11 | 5.1114E-13 |  |
| x^6 y^3 | -2.6123E-10 | 9.3105E-15 |  |
| x^4 y^5 | 9.2584E-11 | -9.3727E-15 |  |
| x^2 y^7 | -3.5550E-11 | 4.3815E-15 |  |
| x^0 y^9 | -8.3440E-12 | -2.1383E-17 |  |
| x^10 y^0 | -1.5327E-12 | -1.1986E-13 |  |
| x^8 y^2 | 3.0961E-12 | 1.5885E-14 |  |
| x^6 y^4 | -2.0536E-12 | -1.0066E-15 |  |
| x^4 y^6 | 3.3855E-12 | 9.7955E-17 |  |
| x^2 y^8 | 3.2588E-13 | -1.4971E-17 |  |
| x^0 y^10 | -1.9104E-13 | 4.3552E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 34 | 0 | -77.838 | 24.599 | 0 | 0 | decenter first |
| 36 | 0 | 95.993 | -24.599 | 0 | 0 | decenter first |
| 38 | 0 | 13.338 | -37.208 | 0 | 0 | decenter first |
| 40 | 0 | -225.7 | 37.208 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.524) and (7.258, 4.524) | 186.56 |  | 3.7 | printed | table 22 |
| my | magnification in y: distance on the screen between the chief rays of two object points, over their distance | object points (0, 1.5) and (0, 10.572) | 186.52 |  | 3.7 | printed | table 22 |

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
  y shift of the screen, -225.7, is not printed. It was chosen so that the magnification in x is the
  printed one. The picture is then sharpest within a few percent of this distance, and its edge lies
  near y = 0.
- So the expected value `mx` is no independent test; `my` is one.
- Examples 5 and 6 of the patent are left out: with the printed numbers of example 5 no screen has a
  sharp picture, and the coefficients of example 6 are rounded to six decimals.
