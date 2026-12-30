# Four curved mirrors for a rear-projection television 15 cm thin, example 7

- lens: US6779897B2/example-7
- source: US6779897B2
- example: Example 7
- type: projection
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a very thin rear-projection television, without any lens. A panel of 17.26 x 9.72 mm
is pictured on a screen of 89 x 50 cm. Four curved mirrors do all the work, and a flat one folds
the way to the screen. The light meets the screen at a steep slant, at 58.6 degrees in the middle.
That would give a slanted and blurred picture, but the mirrors have shapes without an axis of
symmetry that correct it. The whole system is 152.3 mm thick. By Minolta, from the patent "Oblique
projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place and the directions of the axes of every surface in the axes of the
  panel. Its x runs along the light and is z here, its z runs along the long side of the panel and
  is x here. It turns the axes of every second mirror around. Here they are not turned, so the
  signs of the curvature and of all terms of these mirrors are changed. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent has the terms A_i times H^i, with H the distance from the vertex,
  and B_jk times y^j z^k. Both are added up here: the coefficient of x^m y^n is B_nm plus its
  share of the A_i.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 5, diameter 19.
- Aperture: 19 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 55.4182 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -57.0613409 | -50.3954787 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -29.437 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -33.3967872 | 79.6415589 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 112.561909 | -116.5295492 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 208.2899396 | 115.6635237 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -125 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0032111 | 0.00467729 | -0.00638754 | -0.00461352 |
| x^0 y^2 | 0.00373857 | 0.0101265 | -0.00397653 | 0.0385943 |
| x^2 y^1 | -1.353760E-06 | 8.889260E-05 | 5.322230E-05 | 5.567630E-04 |
| x^0 y^3 | -5.013410E-07 | 5.738870E-05 | 8.097100E-05 | 0.00119159 |
| x^4 y^0 | 4.892430E-07 | -8.890000E-07 | 1.666600E-08 | 4.427950E-06 |
| x^2 y^2 | 1.068046E-06 | 2.580000E-06 | 2.242447E-06 | 1.258376E-05 |
| x^0 y^4 | 5.142030E-07 | 1.959000E-06 | 1.383494E-06 | 1.071116E-05 |
| x^4 y^1 | 1.803190E-10 | 1.516750E-07 | -7.402980E-09 | 4.630100E-08 |
| x^2 y^3 | 3.235810E-09 | 2.213540E-07 | 3.691910E-08 | 5.555780E-08 |
| x^0 y^5 | 2.630390E-11 | 5.432540E-08 | -4.938720E-09 | -4.479190E-08 |
| x^6 y^0 | 1.030110E-10 | 3.290000E-09 | -5.712500E-11 | -1.434261E-09 |
| x^4 y^2 | 3.355850E-10 | 1.719000E-08 | -1.038892E-09 | -1.045188E-09 |
| x^2 y^4 | 3.881590E-10 | 2.359000E-08 | -8.281650E-10 | -6.989354E-10 |
| x^0 y^6 | 1.149210E-10 | 8.630000E-09 | -8.539240E-10 | -1.664231E-09 |
| x^6 y^1 |  |  | -6.822840E-12 | -4.540960E-11 |
| x^4 y^3 |  |  | -4.491970E-11 | -1.390050E-11 |
| x^2 y^5 |  |  | -4.624240E-11 | -1.587140E-12 |
| x^0 y^7 |  |  | -1.863220E-11 | -1.232450E-11 |
| x^8 y^0 | 4.812740E-15 | -8.179280E-11 | -6.338500E-15 | 4.782949E-14 |
| x^6 y^2 | 1.925096E-14 | -3.271712E-10 | -2.807116E-13 | -5.344638E-13 |
| x^4 y^4 | 2.887644E-14 | -4.907568E-10 | -9.115514E-13 | 9.022524E-14 |
| x^2 y^6 | 1.925096E-14 | -3.271712E-10 | -8.351746E-13 | 1.227942E-13 |
| x^0 y^8 | 4.812740E-15 | -8.179280E-11 | -1.911179E-13 | -1.968091E-14 |
| x^8 y^1 |  |  | -2.835040E-16 | 9.490100E-16 |
| x^6 y^3 |  |  | -4.512600E-15 | -2.523510E-15 |
| x^4 y^5 |  |  | -8.610530E-15 | 2.069890E-15 |
| x^2 y^7 |  |  | -6.992050E-15 | 1.251830E-15 |
| x^0 y^9 |  |  | -8.972450E-16 | 1.817450E-16 |
| x^10 y^0 | 1.108020E-17 | 3.167190E-13 | -2.619600E-19 | -4.818310E-19 |
| x^8 y^2 | 5.540100E-17 | 1.583595E-12 | -2.840300E-18 | 5.799060E-18 |
| x^6 y^4 | 1.108020E-16 | 3.167190E-12 | -2.527570E-17 | -2.499650E-18 |
| x^4 y^6 | 1.108020E-16 | 3.167190E-12 | -3.065600E-17 | 9.070270E-18 |
| x^2 y^8 | 5.540100E-17 | 1.583595E-12 | -2.312000E-17 | 4.170750E-18 |
| x^0 y^10 | 1.108020E-17 | 3.167190E-13 | -1.309140E-18 | 7.970160E-19 |
| x^12 y^0 |  | -3.232980E-16 |  | -3.173340E-24 |
| x^10 y^2 |  | -1.939788E-15 |  | -1.904004E-23 |
| x^8 y^4 |  | -4.849470E-15 |  | -4.760010E-23 |
| x^6 y^6 |  | -6.465960E-15 |  | -6.346680E-23 |
| x^4 y^8 |  | -4.849470E-15 |  | -4.760010E-23 |
| x^2 y^10 |  | -1.939788E-15 |  | -1.904004E-23 |
| x^0 y^12 |  | -3.232980E-16 |  | -3.173340E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 13.4971 | -18.6396987 | 0 | 0 | decenter first |
| 4 | 0 | -15.7141546 | 18.6396987 | 0 | 0 | decenter first |
| 6 | 0 | -8.7261 | -0.120321 | 0 | 0 | decenter first |
| 8 | 0 | 2.2777581 | 3.3192211 | 0 | 0 | decenter first |
| 10 | 0 | 24.1168567 | 5.9271345 | 0 | 0 | decenter first |
| 12 | 0 | 11.6922142 | -9.1260346 | 0 | 0 | decenter first |
| 14 | 0 | -477.3845 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.86) and (0, -4.86), middle of the stop | 249.1 | mm | 1.2 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (8.63, 0), middle of the stop | 442.8 | mm | 1.0 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.5 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 58.6 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.86), middle of the stop | 36.8 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (8.63, 4.86), middle of the stop | 69.1 | deg | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed F-numbers: 2.5 in the height and 2.5 in the width of the panel.
- Check: light from each of the listed points that fills the stop meets on the image within 0.591
  to 1.279 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
