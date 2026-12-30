# Oblique projection system with 6 lenses and 3 mirrors, 145.1x

- lens: US7239452B2/example-3
- source: US7239452B2
- example: Example 3, Tables 9 to 12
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
last one with a free-form face, and two curved mirrors throw the picture of the display 145.1
times larger onto the screen at a steep angle. A third, flat mirror folds the light once more. The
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
- Aperture: 10.1 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 0), (0, 5.2312), (0, -5.2312), (7.0042, 0), (7.0042,
  5.2312), (7.0042, -5.2312).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.50847 / 61.19 | cover glass, surface S1 in the patent |
| 2 | sphere | infinity | 30.5 | air | surface S2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | 167.967 | 2 | 1.6968 / 55.841 | surface S3 in the patent |
| 5 | sphere | 311.405 | 2.718 | air | stop, surface S4 in the patent |
| 6 | sphere | -39.161 | 2.003 | 1.749 / 27.771 | surface S5 in the patent |
| 7 | sphere | 21.644 | 3.789 | 1.66175 / 57.306 | surface S6 in the patent |
| 8 | sphere | -21.496 | 13.144 | air | surface S7 in the patent |
| 9 | sphere | -74.092 | 5.315 | 1.75599 / 37.788 | surface S8 in the patent |
| 10 | sphere | -23.052 | 32.531 | air | surface S9 in the patent |
| 11 | sphere | -20.283 | 2 | 1.5968 / 38.175 | surface S10 in the patent |
| 12 | sphere | -109.278 | 15.473 | air | surface S11 in the patent |
| 13 | XY polynomial | -34.634 | 2.5 | 1.4914 / 57.82 | surface S12 in the patent |
| 14 | sphere | -34.634 | 22.3458225 | air | surface S13 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | -355.681 | -144.8430874 | mirror | first mirror, aspheric, surface S14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | 49.403 | -244.0054688 | mirror | second mirror, aspheric, surface S15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -307.4834444 | mirror | third mirror, flat, surface S16 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.543430E-05 | 3.080260E-08 | -4.689370E-09 | 7.605330E-11 |
| 16 | 0 | 5.880660E-07 | -2.115130E-10 | 4.523960E-14 | -4.063130E-18 |
| 18 | -4.10779 | -3.016820E-08 | 1.672350E-12 | -5.442630E-17 | 7.434970E-22 |

| term | surface 13 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.0010309 |
| x^0 y^2 | -0.00138828 |
| x^2 y^1 | 7.245100E-05 |
| x^0 y^3 | 5.954710E-05 |
| x^4 y^0 | 2.072160E-07 |
| x^2 y^2 | -2.789470E-06 |
| x^0 y^4 | -4.357370E-07 |
| x^4 y^1 | -3.062060E-07 |
| x^2 y^3 | 8.618370E-09 |
| x^0 y^5 | 1.044310E-07 |
| x^6 y^0 | 1.917340E-09 |
| x^4 y^2 | 3.223170E-08 |
| x^2 y^4 | 2.417990E-08 |
| x^0 y^6 | -5.996870E-09 |
| x^6 y^1 | 1.290500E-09 |
| x^4 y^3 | -8.152630E-10 |
| x^2 y^5 | -2.064220E-09 |
| x^0 y^7 | -2.977370E-11 |
| x^8 y^0 | -1.919670E-11 |
| x^6 y^2 | -1.319310E-10 |
| x^4 y^4 | -1.207010E-10 |
| x^2 y^6 | -8.025510E-11 |
| x^0 y^8 | -2.647350E-11 |
| x^8 y^1 | -2.265500E-12 |
| x^6 y^3 | 1.751050E-12 |
| x^4 y^5 | 9.334330E-12 |
| x^2 y^7 | 1.027270E-11 |
| x^0 y^9 | 1.970080E-12 |
| x^10 y^0 | 4.007830E-14 |
| x^8 y^2 | 1.936830E-13 |
| x^6 y^4 | 8.083200E-14 |
| x^4 y^6 | -1.771640E-13 |
| x^2 y^8 | -2.076630E-13 |
| x^0 y^10 | -3.127050E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.381 | -2.1090086 | 0 | 0 | decenter first |
| 15 | 0 | -5.4483097 | 21.553175 | 0 | 0 | decenter first |
| 17 | 0 | 54.4526947 | -161.9199401 | 0 | -180 | decenter first |
| 19 | 0 | -41.1383347 | -178.4816647 | 0 | -180 | decenter first |
| 21 | 0 | 1014.4255389 | 180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_y | magnification in the direction y, near the middle of the field |  | 145.1 |  | 1.54 | printed | Table 17 in text.md |
| magnification_x | magnification in the direction x, near the middle of the field |  | 145.1 |  | 1.45 | printed | Table 17 in text.md |

## Printed but not compared

- Distortion grids and image surface curves: only as figures.
- Derivatives of the third surface (tables 20 to 23): not compared.

## Notes

- Real rays from the display through the stop were traced in three dimensions to the screen. The
  magnification is 146.4 in y and 145.6 in x (printed 145.1 and 145.1). The corners of the picture
  land within 1.7 % of their place, and the blur is at most 22 micrometers on the display. So the
  tables have no misprint that matters.
- The patent gives the quadric parameter epsilon of the aspheres, which is 1 + K. The table has K.
- The stop is on the back face of the first lens (surface 4 of the patent). Its printed aperture
  radius is 5.05 mm.
- The size of the picture is printed for examples 1, 2 and 4 only. Used is 5.2312 mm from table 18
  for the short side and the 7.0042 mm of example 2 for the long side.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
