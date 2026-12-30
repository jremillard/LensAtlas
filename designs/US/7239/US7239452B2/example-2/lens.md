# Oblique projection system with 6 lenses and 3 mirrors, 94x

- lens: US7239452B2/example-2
- source: US7239452B2
- example: Example 2, Tables 5 to 8
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection system by Konica Minolta for a very flat rear projection television. Six lenses, the
last one with a free-form face, and two curved mirrors throw the picture of the display 94 times
larger onto the screen at a steep angle. A third, flat mirror folds the light once more. The
system is made of tilted and shifted parts and is symmetric only about one plane. The rows run
from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place and the three axis directions of surfaces 3, 14, 15, 16 and of the
  screen in coordinates X, Y, Z. Here z is the X of the patent, y is its Y and x is its -Z. The
  shifts, tilts and distances were calculated from these numbers. Surfaces 3 to 13 have one common
  axis.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients B_jk, with y^j z^k; its z is x here.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 5.
- Aperture: 10.08 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 0), (0, 5.2531), (0, -5.2531), (7.0042, 0), (7.0042,
  5.2531), (7.0042, -5.2531).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.50847 / 61.19 | cover glass, surface S1 in the patent |
| 2 | sphere | infinity | 30.5 | air | surface S2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | 189.997 | 1.816 | 1.6968 / 55.841 | surface S3 in the patent |
| 5 | sphere | 241.982 | 2.334 | air | stop, surface S4 in the patent |
| 6 | sphere | -38.605 | 2.7 | 1.7475 / 27.831 | surface S5 in the patent |
| 7 | sphere | 22.305 | 4.492 | 1.64638 / 58.026 | surface S6 in the patent |
| 8 | sphere | -20.785 | 12.451 | air | surface S7 in the patent |
| 9 | sphere | -74.861 | 5.341 | 1.78136 / 40.894 | surface S8 in the patent |
| 10 | sphere | -23.161 | 31.731 | air | surface S9 in the patent |
| 11 | sphere | -20.196 | 2 | 1.61352 / 40.716 | surface S10 in the patent |
| 12 | sphere | -131.434 | 18.927 | air | surface S11 in the patent |
| 13 | XY polynomial | -35.437 | 2.5 | 1.4914 / 57.82 | surface S12 in the patent |
| 14 | sphere | -35.437 | 23.5016218 | air | surface S13 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | -294.607 | -110.8253452 | mirror | first mirror, aspheric, surface S14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | 47.07 | -181.9653156 | mirror | second mirror, aspheric, surface S15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -234.3944792 | mirror | third mirror, flat, surface S16 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.268380E-05 | 4.170860E-08 | -5.441730E-09 | 7.937520E-11 |
| 16 | 0 | 6.623580E-07 | -2.276100E-10 | 4.680230E-14 | -4.021470E-18 |
| 18 | -4.31472 | -4.915410E-08 | 4.030430E-12 | -1.977130E-16 | 4.055330E-21 |

| term | surface 13 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.00108803 |
| x^0 y^2 | -0.00154043 |
| x^2 y^1 | 7.795930E-05 |
| x^0 y^3 | 6.716680E-05 |
| x^4 y^0 | 6.409840E-07 |
| x^2 y^2 | -2.637050E-06 |
| x^0 y^4 | -1.144950E-06 |
| x^4 y^1 | -3.164440E-07 |
| x^2 y^3 | -6.014600E-08 |
| x^0 y^5 | 1.500420E-07 |
| x^6 y^0 | 5.637910E-10 |
| x^4 y^2 | 2.813340E-08 |
| x^2 y^4 | 3.855180E-08 |
| x^0 y^6 | -6.912210E-09 |
| x^6 y^1 | 1.204400E-09 |
| x^4 y^3 | -5.894320E-10 |
| x^2 y^5 | -2.748560E-09 |
| x^0 y^7 | 5.883950E-11 |
| x^8 y^0 | -1.445030E-11 |
| x^6 y^2 | -1.071160E-10 |
| x^4 y^4 | -1.094490E-10 |
| x^2 y^6 | -8.514420E-11 |
| x^0 y^8 | -2.829220E-11 |
| x^8 y^1 | -1.954890E-12 |
| x^6 y^3 | 1.012040E-12 |
| x^4 y^5 | 7.966730E-12 |
| x^2 y^7 | 1.092280E-11 |
| x^0 y^9 | 1.704300E-12 |
| x^10 y^0 | 3.075660E-14 |
| x^8 y^2 | 1.535910E-13 |
| x^6 y^4 | 7.012490E-14 |
| x^4 y^6 | -1.434080E-13 |
| x^2 y^8 | -2.134190E-13 |
| x^0 y^10 | -2.346510E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.345 | -1.6846843 | 0 | 0 | decenter first |
| 15 | 0 | -5.1352499 | 21.0509835 | 0 | 0 | decenter first |
| 17 | 0 | 40.5092174 | -163.1106134 | 0 | -180 | decenter first |
| 19 | 0 | -12.5412547 | -177.8491467 | 0 | -180 | decenter first |
| 21 | 0 | 671.0304239 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_y | magnification in the direction y, near the middle of the field |  | 94.0 |  | 1.32 | printed | Table 17 in text.md |
| magnification_x | magnification in the direction x, near the middle of the field |  | 94.0 |  | 0.94 | printed | Table 17 in text.md |

## Printed but not compared

- Distortion grids and image surface curves: only as figures.
- Derivatives of the third surface (tables 20 to 23): not compared.

## Notes

- Real rays from the display through the stop were traced in three dimensions to the screen. The
  magnification is 95.1 in y and 94.55 in x (printed 94 and 94). The corners of the picture land
  within 2.1 % of their place, and the blur is at most 38 micrometers on the display. So the
  tables have no misprint that matters.
- The patent gives the quadric parameter epsilon of the aspheres, which is 1 + K. The table has K.
- The stop is on the back face of the first lens (surface 4 of the patent). Its printed aperture
  radius is 5.04 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
