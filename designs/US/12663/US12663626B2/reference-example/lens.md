# Projector lens with a freeform prism, 18 lenses, f/2

- lens: US12663626B2/reference-example
- source: US12663626B2
- example: the reference example, tables 1 to 3, 22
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
| 2 | sphere | infinity | 4.844 | air | surface 3 in the patent |
| 3 | even asphere | 23.640 | 9.740 | 1.68894 / 31.31 | surface 4 in the patent |
| 4 | even asphere | 190.368 | 3.380 | air | surface 5 in the patent |
| 5 | sphere | 22.533 | 1.000 | 2.00069 / 25.46 | surface 6 in the patent |
| 6 | sphere | 13.987 | 8.097 | 1.49700 / 81.61 | surface 7 in the patent |
| 7 | sphere | -32.414 | 1.000 | 2.00330 / 28.27 | surface 8 in the patent |
| 8 | sphere | -871.075 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 53.436 | 4.782 | 1.59522 / 67.73 | surface 10 in the patent |
| 10 | sphere | -23.713 | 1.000 | 1.72151 / 29.28 | surface 11 in the patent |
| 11 | sphere | 177.242 | 11.804 | air | surface 12 in the patent |
| 12 | sphere | 712.719 | 1.000 | 1.73800 / 32.33 | surface 13 in the patent |
| 13 | sphere | 17.617 | 7.016 | 1.75520 / 27.58 | surface 14 in the patent |
| 14 | sphere | -52.949 | 1.870 | air | surface 15 in the patent |
| 15 | sphere | infinity | 15.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 214.618 | 5.090 | 1.74000 / 28.24 | surface 17 in the patent |
| 17 | sphere | -28.588 | 1.000 | 1.73800 / 32.33 | surface 18 in the patent |
| 18 | sphere | -71.754 | 1.000 | air | surface 19 in the patent |
| 19 | sphere | -32.967 | 1.000 | 1.73400 / 51.51 | surface 20 in the patent |
| 20 | sphere | -135.386 | 3.544 | 1.73627 / 31.99 | surface 21 in the patent |
| 21 | sphere | -72.561 | 9.401 | air | surface 22 in the patent |
| 22 | sphere | 66.013 | 4.828 | 1.45650 / 90.27 | surface 23 in the patent |
| 23 | sphere | -180.780 | 0.303 | air | surface 24 in the patent |
| 24 | sphere | 35.235 | 9.321 | 1.48749 / 70.40 | surface 25 in the patent |
| 25 | sphere | -91204.413 | 2.124 | air | surface 26 in the patent |
| 26 | sphere | -129.629 | 1.310 | 1.75520 / 27.58 | surface 27 in the patent |
| 27 | sphere | 31.324 | 7.657 | 1.48746 / 70.03 | surface 28 in the patent |
| 28 | sphere | -215.620 | 16.121 | air | surface 29 in the patent |
| 29 | even asphere | 1330.689 | 3.401 | 1.74077 / 27.71 | surface 30 in the patent |
| 30 | even asphere | 47.717 | 3.446 | air | surface 31 in the patent |
| 31 | even asphere | -227.053 | 4.899 | 1.56500 / 52.96 | surface 32 in the patent |
| 32 | even asphere | -48.989 | 5.713 | air | surface 33 in the patent |
| 33 | XY polynomial | 20.657 | -29.017 | 1.53996 / 59.46 | surface 34 in the patent, prism, entry |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | -69.791 | -11.280 | mirror | surface 35 in the patent, prism, reflection |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 15.413 | mirror | surface 36 in the patent, prism, reflection |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | -41.832 | 683.549 | air | surface 37 in the patent, prism, exit |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity |  |  | image, the screen, surface 38 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.3444E-01 | 1.6112E-06 | -2.3038E-08 | 2.1718E-12 | -1.9671E-13 | -5.7900E-16 | 6.7958E-19 | -8.4165E-21 |
| 4 | 0 | 1.1282E-05 | -2.8071E-08 | -1.2550E-10 | 4.0745E-15 | -8.2255E-16 | -6.0953E-18 | 2.4615E-20 |
| 29 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 30 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 31 | 0 | -3.7565E-06 | 5.0202E-09 | 1.0935E-11 | 1.4521E-14 | 3.8419E-17 | 1.9922E-19 | 6.3075E-22 |
| 32 | 0 | 2.6850E-06 | -2.8883E-09 | -1.4598E-11 | -1.8921E-14 | 1.2833E-16 | 7.1957E-19 | 0 |

| term | surface 33 | surface 35 | surface 39 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -3.6626E-02 | -5.0201E-03 | 1.2863E-03 |
| x^0 y^2 | -3.0920E-02 | 1.6039E-02 | -1.7459E-04 |
| x^2 y^1 | -4.2450E-04 | 6.8899E-05 | -4.4965E-05 |
| x^0 y^3 | 2.4043E-04 | -1.9912E-04 | -1.0149E-04 |
| x^4 y^0 | 6.6819E-05 | 2.9481E-06 | 9.7365E-08 |
| x^2 y^2 | -1.0623E-05 | -2.9717E-06 | -1.9800E-06 |
| x^0 y^4 | 2.5470E-05 | 3.3086E-06 | -2.0452E-06 |
| x^4 y^1 | 1.5893E-06 | 1.4899E-08 | -3.6058E-08 |
| x^2 y^3 | -3.8229E-06 | 4.8387E-08 | 1.6714E-09 |
| x^0 y^5 | 4.5992E-07 | -2.1674E-08 | -2.4963E-08 |
| x^6 y^0 | -4.6399E-07 | 1.6463E-09 | -1.2232E-10 |
| x^4 y^2 | -9.2111E-07 | 1.6257E-09 | -1.3971E-09 |
| x^2 y^4 | -2.7920E-07 | 2.2345E-10 | -5.4383E-10 |
| x^0 y^6 | -9.0818E-08 | -1.6979E-11 | 1.6172E-09 |
| x^6 y^1 | -4.2568E-08 | 1.5367E-10 | -3.4499E-11 |
| x^4 y^3 | -4.5711E-08 | -7.5739E-11 | -1.4602E-10 |
| x^2 y^5 | 1.6981E-08 | 1.2229E-12 |  |
| x^0 y^7 | 2.5658E-09 | 5.9538E-13 |  |
| x^8 y^0 | 2.2488E-10 | -6.7324E-11 |  |
| x^6 y^2 | -3.9123E-09 | 6.3458E-13 |  |
| x^4 y^4 | -1.2725E-09 | 8.6923E-13 |  |
| x^2 y^6 | 3.5468E-10 | -3.6717E-13 |  |
| x^0 y^8 | 1.0048E-10 | 1.2089E-15 |  |
| x^8 y^1 | 1.2395E-11 | 4.0534E-13 |  |
| x^6 y^3 | -2.9867E-10 | 9.6537E-15 |  |
| x^4 y^5 | 9.8080E-11 | -9.3238E-15 |  |
| x^2 y^7 | -3.2970E-11 | 4.3837E-15 |  |
| x^0 y^9 | -5.9066E-12 | -2.1302E-17 |  |
| x^10 y^0 | 1.4990E-12 | -7.2556E-14 |  |
| x^8 y^2 | 3.4946E-14 | 1.4180E-14 |  |
| x^6 y^4 | -6.8970E-12 | -9.9018E-16 |  |
| x^4 y^6 | 3.0759E-12 | 9.7078E-17 |  |
| x^2 y^8 | -1.5496E-12 | -1.4889E-17 |  |
| x^0 y^10 | -3.2717E-13 | 4.4697E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 34 | 0 | -77.924 | 24.186 | 0 | 0 | decenter first |
| 36 | 0 | 95.857 | -24.186 | 0 | 0 | decenter first |
| 38 | 0 | 13.461 | -36.207 | 0 | 0 | decenter first |
| 40 | 0 | -219.0 | 36.207 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.524) and (7.258, 4.524) | 186.53 |  | 3.7 | printed | table 22 |
| my | magnification in y: distance on the screen between the chief rays of two object points, over their distance | object points (0, 1.5) and (0, 10.572) | 186.49 |  | 3.7 | printed | table 22 |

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
  y shift of the screen, -219.0, is not printed. It was chosen so that the magnification in x is the
  printed one. The picture is then sharpest within a few percent of this distance, and its edge lies
  near y = 0.
- So the expected value `mx` is no independent test; `my` is one.
- Examples 5 and 6 of the patent are left out: with the printed numbers of example 5 no screen has a
  sharp picture, and the coefficients of example 6 are rounded to six decimals.
