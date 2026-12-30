# Four curved mirrors for a rear-projection television 14 cm thin, example 6

- lens: US6779897B2/example-6
- source: US6779897B2
- example: Example 6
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
is pictured on a screen of 122 x 68 cm. Four curved mirrors do all the work, and a flat one folds
the way to the screen. The light meets the screen at a steep slant, at 64.3 degrees in the middle.
That would give a slanted and blurred picture, but the mirrors have shapes without an axis of
symmetry that correct it. The whole system is 145 mm thick. By Minolta, from the patent "Oblique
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
- Stop: surface 5, diameter 12.5.
- Aperture: 12.5 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 42.4807 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -119.7318008 | -38.3872873 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -26.5314 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -35.9272832 | 127.3062327 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 250 | -93.9919545 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 247.2799209 | 58.4600365 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -145 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00274651 | 0.00134309 | -0.00347325 | -0.00508913 |
| x^0 y^2 | -0.00200942 | 0.00766855 | -0.00319555 | -0.0028303 |
| x^2 y^1 | 1.569850E-06 | 2.476690E-04 | 3.839200E-06 | -2.791530E-05 |
| x^0 y^3 | 2.139470E-06 | 1.055890E-04 | -4.895980E-06 | -9.525980E-06 |
| x^4 y^0 | -2.763000E-07 | -1.008900E-05 | -2.638400E-08 | 1.793984E-08 |
| x^2 y^2 | -4.534000E-07 | -6.029000E-06 | 1.884800E-08 | -3.667924E-07 |
| x^0 y^4 | -1.898000E-07 | -1.078000E-06 | -1.080630E-07 | -9.418320E-08 |
| x^4 y^1 | -1.181740E-09 | 4.184130E-07 | -6.365630E-11 | 1.048410E-09 |
| x^2 y^3 | 7.562320E-10 | 6.770250E-07 | 1.424880E-09 | -4.577700E-09 |
| x^0 y^5 | 1.032530E-09 | 2.200480E-07 | -6.213250E-10 | -4.293360E-09 |
| x^6 y^0 | 7.500000E-11 | -1.560000E-08 | -2.347000E-13 | -1.560100E-12 |
| x^4 y^2 | 1.990000E-10 | -4.893000E-08 | -4.167600E-12 | 2.673850E-11 |
| x^2 y^4 | 4.350000E-10 | -3.509000E-08 | 8.586400E-12 | -5.383750E-11 |
| x^0 y^6 | 1.400000E-10 | -5.920000E-09 | 5.116170E-11 | -1.568889E-10 |
| x^6 y^1 |  |  | -1.118490E-14 | -1.670180E-14 |
| x^4 y^3 |  |  | -1.101350E-13 | 6.246860E-13 |
| x^2 y^5 |  |  | -1.493910E-13 | -6.921910E-14 |
| x^0 y^7 |  |  | 1.217150E-12 | -1.039500E-12 |
| x^8 y^0 | -3.590700E-13 | -1.287740E-10 | -1.602000E-17 | 6.406000E-17 |
| x^6 y^2 | -1.436280E-12 | -5.150960E-10 | 1.128600E-16 | -7.775000E-16 |
| x^4 y^4 | -2.154420E-12 | -7.726440E-10 | -3.740600E-16 | 7.464200E-15 |
| x^2 y^6 | -1.436280E-12 | -5.150960E-10 | -2.219440E-15 | 9.955800E-15 |
| x^0 y^8 | -3.590700E-13 | -1.287740E-10 | -4.753118E-15 | 4.162670E-14 |
| x^8 y^1 |  |  | 7.818350E-19 | 1.893840E-19 |
| x^6 y^3 |  |  | 1.719140E-18 | -2.547040E-17 |
| x^4 y^5 |  |  | 3.415380E-17 | 4.946810E-17 |
| x^2 y^7 |  |  | -8.785330E-17 | 1.397270E-16 |
| x^0 y^9 |  |  | -2.253330E-16 | 7.838330E-16 |
| x^10 y^0 | 3.893950E-16 | 1.954830E-12 | 1.210000E-21 | -3.930000E-21 |
| x^8 y^2 | 1.946975E-15 | 9.774150E-12 | 1.350000E-21 | -9.950000E-21 |
| x^6 y^4 | 3.893950E-15 | 1.954830E-11 | 1.790000E-20 | -2.040000E-19 |
| x^4 y^6 | 3.893950E-15 | 1.954830E-11 | 3.245000E-19 | 1.859000E-19 |
| x^2 y^8 | 1.946975E-15 | 9.774150E-12 | -1.094050E-18 | 6.075500E-19 |
| x^0 y^10 | 3.893950E-16 | 1.954830E-12 | -6.763200E-19 | 3.906170E-18 |
| x^12 y^0 |  | -7.653600E-15 |  |  |
| x^10 y^2 |  | -4.592160E-14 |  |  |
| x^8 y^4 |  | -1.148040E-13 |  |  |
| x^6 y^6 |  | -1.530720E-13 |  |  |
| x^4 y^8 |  | -1.148040E-13 |  |  |
| x^2 y^10 |  | -4.592160E-14 |  |  |
| x^0 y^12 |  | -7.653600E-15 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -11.1468 | 0.8709159 | 0 | 0 | decenter first |
| 4 | 0 | -6.4374214 | -0.8709159 | 0 | 0 | decenter first |
| 6 | 0 | -3.8218 | 6.5692471 | 0 | 0 | decenter first |
| 8 | 0 | -33.4838081 | -12.5044748 | 0 | 0 | decenter first |
| 10 | 0 | -48.4826413 | 21.4627123 | 0 | 0 | decenter first |
| 12 | 0 | 147.6299631 | -15.5274847 | 0 | 0 | decenter first |
| 14 | 0 | -626.5924 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.86) and (0, -4.86), middle of the stop | 342.4 | mm | 1.0 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (8.63, 0), middle of the stop | 608.8 | mm | 1.0 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.5 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 64.3 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.86), middle of the stop | 40.2 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (8.63, 4.86), middle of the stop | 73.2 | deg | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed F-numbers: 3.4 in the height and 3.3 in the width of the panel.
- Check: light from each of the listed points that fills the stop meets on the image within 0.564
  to 1.892 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
