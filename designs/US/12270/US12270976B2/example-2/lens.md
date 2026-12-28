# Projector lens with a freeform prism, 13 lenses, f/2.8

- lens: US12270976B2/example-2
- source: US12270976B2
- example: example 2, tables 4 to 6
- type: projection lens
- elements: 14
- surfaces: even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 2.8
- half_field_deg: not given
- numerical_aperture: 0.1786
- object_field_mm: 10.588 x 5.956
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 13 lenses make a real image in front of or inside a glass prism. The light then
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
- Stop: surface 12.
- Numerical aperture at the object 0.1786.
- Fields, object height in mm as (x, y): (0, 2), (5.294, 2), (0, 4.978), (5.294, 4.978), (0, 7.956).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 34, plane.

| position | diagonal of the picture (inch) | d4 | d8 | d21 | d25 | d32 |
|---|---|---|---|---|---|---|
| 1 | 100 | 1.428 | 2.682 | 22.145 | 2.895 | 890.000 |
| 2 | 80 | 1.500 | 2.610 | 22.040 | 3.000 | 337.739 |
| 3 | 60 | 1.566 | 2.544 | 21.837 | 3.203 | -212.800 |

The spaces d change with the size of the picture. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.900 | 1.5168 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 13.638 | air | surface 3 in the patent |
| 3 | even asphere | 17.060 | 10.000 | 1.6180 / 63.39 | surface 4 in the patent |
| 4 | even asphere | 80.120 | d4 | air | surface 5 in the patent |
| 5 | sphere | 15.090 | 0.700 | 2.0010 / 29.13 | surface 6 in the patent |
| 6 | sphere | 9.920 | 11.400 | 1.4970 / 81.61 | surface 7 in the patent |
| 7 | sphere | -20.371 | 0.700 | 1.9538 / 32.32 | surface 8 in the patent |
| 8 | sphere | 963.890 | d8 | air | surface 9 in the patent |
| 9 | sphere | -152.245 | 0.700 | 2.0010 / 29.13 | surface 10 in the patent |
| 10 | sphere | 22.793 | 4.400 | 1.5673 / 42.84 | surface 11 in the patent |
| 11 | sphere | -48.810 | 14.000 | air | surface 12 in the patent |
| 12 | sphere | infinity | 1.100 | air | stop, surface 13 in the patent |
| 13 | sphere | 378.131 | 9.000 | 1.8467 / 23.78 | surface 14 in the patent |
| 14 | sphere | -33.560 | 33.190 | air | surface 15 in the patent |
| 15 | sphere | -19.195 | 1.200 | 1.7725 / 49.62 | surface 16 in the patent |
| 16 | sphere | -65.610 | 0.300 | air | surface 17 in the patent |
| 17 | sphere | 39.045 | 6.000 | 1.5814 / 40.89 | surface 18 in the patent |
| 18 | sphere | -132.990 | 6.240 | air | surface 19 in the patent |
| 19 | sphere | 29.455 | 12.400 | 1.4370 / 95.10 | surface 20 in the patent |
| 20 | sphere | -36.800 | 1.500 | 2.0027 / 19.32 | surface 21 in the patent |
| 21 | sphere | 214.536 | d21 | air | surface 22 in the patent |
| 22 | even asphere | -768.012 | 9.000 | 1.9212 / 23.96 | surface 23 in the patent |
| 23 | even asphere | 44.630 | 2.800 | air | surface 24 in the patent |
| 24 | sphere | 57.218 | 8.500 | 1.6204 / 60.34 | surface 25 in the patent |
| 25 | sphere | -47.834 | d25 | air | surface 26 in the patent |
| 26 | XY polynomial | 81.710 | -30.763 | 1.5300 / 55.84 | surface 27 in the patent, prism, entry |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | -48.193 | -19.382 | mirror | surface 28 in the patent, prism, reflection |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | 13.566 | mirror | surface 29 in the patent, prism, reflection |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | -29.511 | d32 | air | surface 30 in the patent, prism, exit |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity |  |  | image, the screen, surface 31 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.3827E-01 | 4.4126E-06 | -1.4161E-08 | 1.5349E-11 | 6.9128E-14 | -1.2152E-14 | 9.0561E-17 | -3.0077E-19 |
| 4 | 0 | 2.3059E-05 | -1.3206E-08 | -9.5211E-10 | 3.4350E-12 | 6.7620E-15 | -2.3105E-16 | 7.0088E-19 |
| 22 | 0 | 5.7493E-05 | -1.5100E-07 | 3.9099E-10 | -5.9278E-13 | 3.6158E-16 | 2.1397E-19 | -2.6529E-22 |
| 23 | 1.7682E+00 | 1.9949E-05 | -6.9656E-08 | 1.9160E-10 | 2.8521E-13 | -1.4532E-15 | 6.0833E-19 | 2.7249E-21 |

| term | surface 26 | surface 28 | surface 32 |
|---|---|---|---|
| K | 0 | -5.9097E-01 | 0 |
| x^2 y^0 |  | 4.2163E-03 |  |
| x^0 y^2 | -3.7834E-03 | 2.3559E-02 | -1.8646E-03 |
| x^2 y^1 | -4.5061E-04 | -3.7905E-05 | -4.4431E-06 |
| x^0 y^3 | -2.4864E-04 | -5.3760E-04 | 2.8952E-06 |
| x^4 y^0 | 2.9601E-05 | -1.8075E-06 | -3.2490E-07 |
| x^2 y^2 | -9.5001E-06 | -1.5516E-05 | 8.9302E-07 |
| x^0 y^4 | -2.1195E-06 | 1.2656E-05 | 2.4827E-06 |
| x^4 y^1 | 9.2859E-07 | 4.1627E-08 | -2.2883E-08 |
| x^2 y^3 | 8.0312E-07 | 3.1675E-07 | 1.7533E-07 |
| x^0 y^5 | -4.0581E-07 | -1.3957E-07 | 3.1900E-08 |
| x^6 y^0 | -3.1116E-07 | -4.8925E-08 | 7.9375E-10 |
| x^4 y^2 | -7.6025E-07 | 1.9347E-08 | 1.0228E-09 |
| x^2 y^4 | -4.1987E-07 | 3.0593E-09 | 8.0796E-09 |
| x^0 y^6 | -1.5297E-07 | -1.3543E-10 | 1.4515E-10 |
| x^6 y^1 | -7.1286E-09 | 9.0594E-10 | -1.5908E-12 |
| x^4 y^3 | -1.5597E-08 | -1.0348E-09 | 1.1618E-10 |
| x^2 y^5 | -1.4393E-09 | 4.9343E-11 |  |
| x^0 y^7 | 6.7106E-10 | 1.0754E-11 |  |
| x^8 y^0 | 2.8747E-10 | -1.7991E-10 |  |
| x^6 y^2 | 7.7759E-10 | 5.7596E-12 |  |
| x^4 y^4 | 6.6699E-10 | 2.3734E-11 |  |
| x^2 y^6 | 3.0014E-10 | -8.6300E-12 |  |
| x^0 y^8 | 9.4282E-11 | 5.5794E-14 |  |
| x^8 y^1 |  | 7.0212E-13 |  |
| x^6 y^3 |  | 1.1197E-12 |  |
| x^4 y^5 |  | -3.8515E-13 |  |
| x^2 y^7 |  | 1.7608E-13 |  |
| x^0 y^9 |  | -6.4324E-16 |  |
| x^10 y^0 |  | -5.8693E-14 |  |
| x^8 y^2 |  | 4.7781E-14 |  |
| x^6 y^4 |  | -2.2445E-14 |  |
| x^4 y^6 |  | 3.2578E-15 |  |
| x^2 y^8 |  | -1.1615E-15 |  |
| x^0 y^10 |  | -2.7341E-18 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 27 | 0 | -47.380 | 48.770 | 0 | 0 | decenter first |
| 29 | 0 | 79.600 | -2.620 | 0 | 0 | decenter first |
| 31 | 0 | -1.580 | -37.910 | 0 | 0 | decenter first |
| 33 | 0 | -261.015 | 81.762 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 2) and (5.294, 2), position 1 | 1107 | mm | 22 | printed | table 4: a picture of 100 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The picture is sharp on the screen in all three positions. Its width agrees with the
  printed diagonal within 2%.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The indices at the d line are used here. The patent also gives those at 550 nm.
- US12504680B2 has the same lens as its example 6.
- Table 4 marks surfaces 29 and 30 as reflecting, and table 6 gives its third column to surface 29.
  Both labels are shifted by one: surfaces 28 and 29 are the mirrors, and the third column with the
  radius -29.511 belongs to surface 30, which has this radius in table 4. Only then the light passes
  and the picture is sharp and has the printed size.
