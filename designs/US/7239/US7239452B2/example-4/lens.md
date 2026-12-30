# Oblique projection system with 6 lenses and 3 mirrors, 83.6x

- lens: US7239452B2/example-4
- source: US7239452B2
- example: Example 4, Tables 13 to 16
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
last one with a free-form face, and two curved mirrors throw the picture of the display 83.6 times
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
- Aperture: 10.32 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 0), (0, 4.104), (0, -4.104), (5.472, 0), (5.472,
  4.104), (5.472, -4.104).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.50847 / 61.19 | cover glass, surface S1 in the patent |
| 2 | sphere | infinity | 30.5 | air | surface S2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | 183.798 | 1.634 | 1.6968 / 55.841 | surface S3 in the patent |
| 5 | sphere | infinity | 2.396 | air | stop, surface S4 in the patent |
| 6 | sphere | -37.657 | 1.532 | 1.72384 / 28.843 | surface S5 in the patent |
| 7 | sphere | 19.858 | 4.632 | 1.62849 / 58.933 | surface S6 in the patent |
| 8 | sphere | -20.822 | 12.341 | air | surface S7 in the patent |
| 9 | sphere | -89.448 | 5.313 | 1.74845 / 43.897 | surface S8 in the patent |
| 10 | sphere | -22.838 | 32.274 | air | surface S9 in the patent |
| 11 | sphere | -18.413 | 2 | 1.59201 / 46.803 | surface S10 in the patent |
| 12 | sphere | -251.701 | 22.283 | air | surface S11 in the patent |
| 13 | XY polynomial | -35.699 | 2.5 | 1.4914 / 57.82 | surface S12 in the patent |
| 14 | sphere | -35.699 | 21.1224225 | air | surface S13 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | -241.953 | -103.4262353 | mirror | first mirror, aspheric, surface S14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | 36.985 | -119.8167742 | mirror | second mirror, aspheric, surface S15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -160.0279763 | mirror | third mirror, flat, surface S16 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.862500E-05 | -1.172980E-08 | -3.045730E-09 | 4.838660E-11 |
| 16 | 0 | 7.403450E-07 | -2.494930E-10 | 5.334390E-14 | -4.967320E-18 |
| 18 | -3.9242 | -6.680390E-08 | 6.162540E-12 | -3.634010E-16 | 9.720070E-21 |

| term | surface 13 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.00155333 |
| x^0 y^2 | -0.00186149 |
| x^2 y^1 | 1.451520E-04 |
| x^0 y^3 | 1.447990E-04 |
| x^4 y^0 | 6.046590E-07 |
| x^2 y^2 | -5.158580E-06 |
| x^0 y^4 | -3.810650E-06 |
| x^4 y^1 | -4.606850E-07 |
| x^2 y^3 | -3.772100E-07 |
| x^0 y^5 | 1.356990E-07 |
| x^6 y^0 | -1.583570E-09 |
| x^4 y^2 | 4.825600E-08 |
| x^2 y^4 | 8.791680E-08 |
| x^0 y^6 | 4.158200E-10 |
| x^6 y^1 | 1.633090E-09 |
| x^4 y^3 | -7.582400E-10 |
| x^2 y^5 | -5.553130E-09 |
| x^0 y^7 | -6.258680E-10 |
| x^8 y^0 | -8.671460E-12 |
| x^6 y^2 | -1.727630E-10 |
| x^4 y^4 | -3.616710E-10 |
| x^2 y^6 | -1.661120E-10 |
| x^0 y^8 | -2.701240E-11 |
| x^8 y^1 | -2.525690E-12 |
| x^6 y^3 | 6.521780E-12 |
| x^4 y^5 | 3.215130E-11 |
| x^2 y^7 | 2.500470E-11 |
| x^0 y^9 | 3.731320E-12 |
| x^10 y^0 | 3.146830E-14 |
| x^8 y^2 | 1.704150E-13 |
| x^6 y^4 | -8.257820E-14 |
| x^4 y^6 | -7.969130E-13 |
| x^2 y^8 | -5.700780E-13 |
| x^0 y^10 | -7.871750E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.961 | -3.1814192 | 0 | 0 | decenter first |
| 15 | 0 | -7.8934399 | 23.4792834 | 0 | 0 | decenter first |
| 17 | 0 | 42.9825006 | -161.4519268 | 0 | -180 | decenter first |
| 19 | 0 | -67.5759153 | -177.9093688 | 0 | -180 | decenter first |
| 21 | 0 | 529.9729153 | 180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_y | magnification in the direction y, near the middle of the field |  | 83.6 |  | 0.84 | printed | Table 17 in text.md |
| magnification_x | magnification in the direction x, near the middle of the field |  | 83.9 |  | 0.84 | printed | Table 17 in text.md |

## Printed but not compared

- Distortion grids and image surface curves: only as figures.
- Derivatives of the third surface (tables 20 to 23): not compared.

## Notes

- Real rays from the display through the stop were traced in three dimensions to the screen. The
  magnification is 83.59 in y and 83.86 in x (printed 83.6 and 83.9). The corners of the picture
  land within 0.4 % of their place, and the blur is at most 12 micrometers on the display. So the
  tables have no misprint that matters.
- The patent gives the quadric parameter epsilon of the aspheres, which is 1 + K. The table has K.
- The stop is on the back face of the first lens (surface 4 of the patent). Its printed aperture
  radius is 5.16 mm.
- Two numbers in the first row of the second half of table 16 are printed without a gap between
  the columns; they are B_05 and B_06.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
