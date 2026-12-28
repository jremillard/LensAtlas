# Projector lens with a freeform prism, 16 lenses, f/2

- lens: US12663626B2/example-4
- source: US12663626B2
- example: example 4, tables 13 to 15, 22
- type: projection lens
- elements: 17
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
apparatus". First, 16 lenses make a real image in front of or inside a glass prism. The light then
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
- Image: surface 39, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.000 | 1.51680 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 2.284 | air | surface 3 in the patent |
| 3 | even asphere | 22.737 | 8.541 | 1.69453 / 30.66 | surface 4 in the patent |
| 4 | even asphere | 457.221 | 3.325 | air | surface 5 in the patent |
| 5 | sphere | 21.800 | 1.000 | 2.00069 / 25.46 | surface 6 in the patent |
| 6 | sphere | 13.757 | 8.530 | 1.49700 / 81.61 | surface 7 in the patent |
| 7 | sphere | -37.288 | 1.000 | 2.00330 / 28.27 | surface 8 in the patent |
| 8 | sphere | -340.890 | 0.100 | air | surface 9 in the patent |
| 9 | sphere | 55.360 | 5.104 | 1.59522 / 67.73 | surface 10 in the patent |
| 10 | sphere | -19.470 | 1.000 | 1.72151 / 29.28 | surface 11 in the patent |
| 11 | sphere | 182.483 | 9.368 | air | surface 12 in the patent |
| 12 | sphere | 911.565 | 1.000 | 1.73800 / 32.33 | surface 13 in the patent |
| 13 | sphere | 14.595 | 5.497 | 1.75520 / 27.58 | surface 14 in the patent |
| 14 | sphere | -53.689 | 3.453 | air | surface 15 in the patent |
| 15 | sphere | infinity | 14.000 | air | stop, surface 16 in the patent |
| 16 | sphere | 145.862 | 5.371 | 1.78474 / 25.91 | surface 17 in the patent |
| 17 | sphere | -66.501 | 1.314 | air | surface 18 in the patent |
| 18 | sphere | -30.484 | 1.549 | 1.72903 / 54.04 | surface 19 in the patent |
| 19 | sphere | -70.142 | 6.294 | air | surface 20 in the patent |
| 20 | sphere | 54.785 | 4.329 | 1.45650 / 90.27 | surface 21 in the patent |
| 21 | sphere | -203.099 | 0.300 | air | surface 22 in the patent |
| 22 | sphere | 27.212 | 6.466 | 1.49700 / 81.61 | surface 23 in the patent |
| 23 | sphere | -1757.130 | 1.049 | air | surface 24 in the patent |
| 24 | sphere | -100.520 | 1.000 | 1.75520 / 27.58 | surface 25 in the patent |
| 25 | sphere | 44.258 | 5.227 | 1.49700 / 81.61 | surface 26 in the patent |
| 26 | sphere | -132.626 | 12.457 | air | surface 27 in the patent |
| 27 | even asphere | 4297.819 | 1.000 | 1.92119 / 23.96 | surface 28 in the patent |
| 28 | even asphere | 37.384 | 0.718 | air | surface 29 in the patent |
| 29 | even asphere | 173.104 | 5.679 | 1.58913 / 61.25 | surface 30 in the patent |
| 30 | even asphere | -124.217 | 3.000 | air | surface 31 in the patent |
| 31 | XY polynomial | 20.899 | -42.404 | 1.85135 / 40.10 | surface 32 in the patent, prism, entry |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | -70.415 | 0.634 | mirror | surface 33 in the patent, prism, reflection |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 13.153 | mirror | surface 34 in the patent, prism, reflection |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | -32.807 | 680.552 | air | surface 35 in the patent, prism, exit |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity |  |  | image, the screen, surface 36 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.2132E-01 | 1.9250E-06 | -2.6525E-08 | -2.3889E-11 | -3.1723E-13 | -6.0647E-16 | 1.5992E-18 | -3.4628E-20 |
| 4 | 0 | 1.7666E-05 | -3.6877E-08 | -1.5143E-10 | -2.0198E-14 | -1.9150E-15 | -1.4624E-17 | 5.6436E-20 |
| 27 | 0 | 1.5164E-05 | -1.4803E-08 | 1.6813E-11 | -9.7800E-15 | -1.7306E-18 | -4.9402E-21 | 4.2862E-23 |
| 28 | -1.2412E+01 | 1.8620E-06 | -5.4549E-09 | -6.2680E-13 | 2.2122E-15 | 5.0329E-18 | 3.1670E-20 | 3.7710E-23 |
| 29 | 0 | 2.2350E-05 | 2.7740E-08 | 5.9355E-11 | 1.2351E-13 | -9.5729E-16 | -4.2158E-18 | 5.6704E-20 |
| 30 | 0 | -7.4551E-06 | 1.1377E-08 | -2.3254E-11 | -5.3615E-13 | 1.8337E-16 | 1.9260E-17 | 0 |

| term | surface 31 | surface 33 | surface 37 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -3.0324E-02 | -3.3624E-02 | 4.9675E-04 |
| x^0 y^2 | -2.7024E-02 | 1.5867E-02 | 1.7931E-04 |
| x^2 y^1 | 2.0557E-04 | 3.8149E-04 | -1.6361E-05 |
| x^0 y^3 | 5.9991E-04 | -1.9859E-04 | -5.6739E-05 |
| x^4 y^0 | -2.8516E-06 | 1.4312E-05 | -7.2104E-08 |
| x^2 y^2 | -3.6863E-06 | -1.0091E-06 | -1.6994E-06 |
| x^0 y^4 | 5.9176E-05 | 3.3176E-06 | -2.9266E-06 |
| x^4 y^1 | -9.3577E-06 | -1.1895E-08 | 2.0870E-08 |
| x^2 y^3 | -1.0198E-05 | 5.3893E-08 | -7.9519E-08 |
| x^0 y^5 | 1.5539E-06 | -2.1516E-08 | -5.7835E-08 |
| x^6 y^0 | -1.0748E-07 | 5.2912E-08 | 1.2786E-10 |
| x^4 y^2 | -2.6669E-06 | 2.4153E-10 | -3.8258E-09 |
| x^2 y^4 | -8.8968E-07 | 1.2759E-10 | -2.3465E-09 |
| x^0 y^6 | -3.0791E-07 | -1.4836E-11 | 2.6879E-09 |
| x^6 y^1 | -8.9403E-08 | 2.1587E-10 | -1.4596E-10 |
| x^4 y^3 | -9.6386E-08 | -9.5086E-11 | -2.5449E-10 |
| x^2 y^5 | 9.1842E-08 | -4.6622E-13 |  |
| x^0 y^7 | 1.2391E-08 | 6.1199E-13 |  |
| x^8 y^0 | -4.4227E-09 | -1.4592E-10 |  |
| x^6 y^2 | -2.3402E-08 | -2.7243E-12 |  |
| x^4 y^4 | -3.4506E-09 | 7.3381E-13 |  |
| x^2 y^6 | -7.9162E-10 | -3.8214E-13 |  |
| x^0 y^8 | 2.4006E-10 | 1.4394E-15 |  |
| x^8 y^1 | 4.2894E-10 | 1.2705E-12 |  |
| x^6 y^3 | -1.0388E-09 | -4.6427E-14 |  |
| x^4 y^5 | 5.1028E-10 | -8.8501E-15 |  |
| x^2 y^7 | -3.0100E-10 | 4.3542E-15 |  |
| x^0 y^9 | -4.7611E-11 | -2.0653E-17 |  |
| x^10 y^0 | 2.2650E-11 | -7.9420E-13 |  |
| x^8 y^2 | 1.0181E-10 | 5.1038E-14 |  |
| x^6 y^4 | 1.8067E-11 | -1.4507E-15 |  |
| x^4 y^6 | 5.8798E-11 | 1.4068E-16 |  |
| x^2 y^8 | 4.4328E-12 | -1.3956E-17 |  |
| x^0 y^10 | -1.6737E-13 | 2.4801E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 32 | 0 | -79.143 | 26.073 | 0 | 0 | decenter first |
| 34 | 0 | 95.136 | -26.073 | 0 | 0 | decenter first |
| 36 | 0 | 17.560 | -44.550 | 0 | 0 | decenter first |
| 38 | 0 | -279.1 | 44.550 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification in x: distance on the screen between the chief rays of two object points, over their distance | object points (0, 4.524) and (7.258, 4.524) | 186.48 |  | 3.7 | printed | table 22 |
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
- Corrected: the patent prints 0.000 as the shift and the tilt of the screen (surface 36). In the
  examples 1, 5 and 7 of US12504680B2, a patent of the same kind, the tilts add up to zero there, so
  that the screen is parallel to the picture element. With this tilt the picture is a rectangle. The
  y shift of the screen, -279.1, is not printed. It was chosen so that the magnification in x is the
  printed one. The picture is then sharpest within a few percent of this distance, and its edge lies
  near y = 0.
- So the expected value `mx` is no independent test; `my` is one.
- Examples 5 and 6 of the patent are left out: with the printed numbers of example 5 no screen has a
  sharp picture, and the coefficients of example 6 are rounded to six decimals.
