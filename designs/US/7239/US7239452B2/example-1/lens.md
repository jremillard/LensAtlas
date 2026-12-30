# Oblique projection system with 6 lenses and 3 mirrors, 50.6x

- lens: US7239452B2/example-1
- source: US7239452B2
- example: Example 1, Tables 1 to 4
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
last one with a free-form face, and two curved mirrors throw the picture of the display 50.6 times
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
- Aperture: 10.56 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 0), (0, 4.9248), (0, -4.9248), (8.7552, 0), (8.7552,
  4.9248), (8.7552, -4.9248).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.50847 / 61.19 | cover glass, surface S1 in the patent |
| 2 | sphere | infinity | 30.5 | air | surface S2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | 489.538 | 1.842 | 1.6968 / 55.841 | surface S3 in the patent |
| 5 | sphere | infinity | 2.39 | air | stop, surface S4 in the patent |
| 6 | sphere | -37.741 | 1.819 | 1.72378 / 28.846 | surface S5 in the patent |
| 7 | sphere | 19.187 | 4.851 | 1.62813 / 58.952 | surface S6 in the patent |
| 8 | sphere | -20.815 | 12.177 | air | surface S7 in the patent |
| 9 | sphere | -90.903 | 5.429 | 1.75228 / 42.465 | surface S8 in the patent |
| 10 | sphere | -22.891 | 31.731 | air | surface S9 in the patent |
| 11 | sphere | -19.07 | 2 | 1.57106 / 42.868 | surface S10 in the patent |
| 12 | sphere | -201.14 | 11.065 | air | surface S11 in the patent |
| 13 | XY polynomial | -38.873 | 3.097 | 1.4914 / 57.82 | surface S12 in the patent |
| 14 | sphere | -38.873 | 20.4269751 | air | surface S13 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | -239.421 | -96.7013731 | mirror | first mirror, aspheric, surface S14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | 51.216 | -111.6305879 | mirror | second mirror, aspheric, surface S15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -149.9901165 | mirror | third mirror, flat, surface S16 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.004660E-05 | -7.396710E-08 | -1.751970E-09 | 4.121760E-11 |
| 16 | 0 | 7.632560E-07 | -2.527070E-10 | 5.175860E-14 | -4.539000E-18 |
| 18 | -4.82885 | -6.527730E-08 | 6.181840E-12 | -3.454590E-16 | 8.191570E-21 |

| term | surface 13 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.0017979 |
| x^0 y^2 | -0.00235851 |
| x^2 y^1 | 1.195080E-04 |
| x^0 y^3 | 1.271000E-04 |
| x^4 y^0 | 9.817170E-07 |
| x^2 y^2 | -3.374740E-06 |
| x^0 y^4 | -2.728770E-06 |
| x^4 y^1 | -3.845500E-07 |
| x^2 y^3 | -2.332140E-07 |
| x^0 y^5 | 2.050420E-07 |
| x^6 y^0 | 8.762550E-10 |
| x^4 y^2 | 4.764390E-08 |
| x^2 y^4 | 8.318970E-08 |
| x^0 y^6 | -1.413760E-09 |
| x^6 y^1 | 1.273410E-09 |
| x^4 y^3 | -7.993350E-10 |
| x^2 y^5 | -5.876260E-09 |
| x^0 y^7 | -7.383270E-10 |
| x^8 y^0 | -8.169950E-12 |
| x^6 y^2 | -1.507660E-10 |
| x^4 y^4 | -3.517420E-10 |
| x^2 y^6 | -1.556950E-10 |
| x^0 y^8 | -2.695490E-11 |
| x^8 y^1 | -1.897060E-12 |
| x^6 y^3 | 4.614760E-12 |
| x^4 y^5 | 3.200650E-11 |
| x^2 y^7 | 2.667900E-11 |
| x^0 y^9 | 3.961590E-12 |
| x^10 y^0 | 2.680210E-14 |
| x^8 y^2 | 2.009880E-13 |
| x^6 y^4 | 2.100220E-14 |
| x^4 y^6 | -7.517770E-13 |
| x^2 y^8 | -5.983740E-13 |
| x^0 y^10 | -7.283740E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.567 | -2.5104594 | 0 | 0 | decenter first |
| 15 | 0 | -6.756721 | 22.6306252 | 0 | 0 | decenter first |
| 17 | 0 | 37.1551331 | -163.204459 | 0 | -180 | decenter first |
| 19 | 0 | -5.6937509 | -177.155903 | 0 | -180 | decenter first |
| 21 | 0 | 360.3555951 | 180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_y | magnification in the direction y, near the middle of the field |  | 50.6 |  | 0.51 | printed | Table 17 in text.md |
| magnification_x | magnification in the direction x, near the middle of the field |  | 50.7 |  | 0.51 | printed | Table 17 in text.md |

## Printed but not compared

- Distortion grids and image surface curves: only as figures.
- Derivatives of the third surface (tables 20 to 23): not compared.

## Notes

- Real rays from the display through the stop were traced in three dimensions to the screen. The
  magnification is 50.54 in y and 50.75 in x (printed 50.6 and 50.7). The corners of the picture
  land within 0.5 % of their place, and the blur is at most 17 micrometers on the display. So the
  tables have no misprint that matters.
- The patent gives the quadric parameter epsilon of the aspheres, which is 1 + K. The table has K.
- The stop is on the back face of the first lens (surface 4 of the patent). Its printed aperture
  radius is 5.28 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
