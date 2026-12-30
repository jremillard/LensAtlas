# Four curved mirrors for a rear-projection television 12 cm thin, example 5

- lens: US6779897B2/example-5
- source: US6779897B2
- example: Example 5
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
the way to the screen. The light meets the screen at a steep slant, at 59.8 degrees in the middle.
That would give a slanted and blurred picture, but the mirrors have shapes without an axis of
symmetry that correct it. The whole system is 120 mm thick. By Minolta, from the patent "Oblique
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
- Stop: surface 5, diameter 17.4.
- Aperture: 17.4 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 43.5704 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -91.4494742 | -13.5046772 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -51.4357 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -23.1513636 | 106.1816939 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 157.1338781 | -87.1256466 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 208.5940759 | 56.2571852 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -120 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00134491 | 0.00969251 | -0.00445623 | -0.00505181 |
| x^0 y^2 | -4.435840E-04 | 0.0166596 | -0.00389379 | -0.00309395 |
| x^2 y^1 | 1.893610E-06 | 2.445190E-04 | 9.382730E-06 | -2.550580E-05 |
| x^0 y^3 | 2.319830E-06 | 9.468000E-05 | -6.306570E-06 | -1.115830E-05 |
| x^4 y^0 | -1.525000E-07 | -2.139000E-06 | -7.518000E-08 | 2.122200E-08 |
| x^2 y^2 | -2.426000E-07 | 9.587000E-06 | -9.607000E-09 | -3.745830E-07 |
| x^0 y^4 | -4.190000E-08 | 6.992000E-06 | -1.495120E-07 | -8.494100E-08 |
| x^4 y^1 | -7.531810E-10 | 4.814060E-07 | -5.644460E-10 | 1.364750E-09 |
| x^2 y^3 | 1.790140E-09 | 5.706250E-07 | 2.037680E-09 | -4.511420E-09 |
| x^0 y^5 | 1.230980E-09 | 1.359810E-07 | 5.535030E-10 | -5.431110E-09 |
| x^6 y^0 | -2.200000E-11 | 1.540000E-09 | -2.583000E-13 | -3.200100E-12 |
| x^4 y^2 | 5.420000E-10 | 3.040000E-09 | -9.739200E-12 | 3.529160E-11 |
| x^2 y^4 | 9.990000E-10 | 1.364000E-08 | 2.648580E-11 | -1.990240E-11 |
| x^0 y^6 | 6.500000E-11 | 1.108000E-08 | 2.427340E-11 | -2.569518E-10 |
| x^6 y^1 |  |  | -1.900820E-14 | -5.949970E-14 |
| x^4 y^3 |  |  | -6.315780E-14 | 8.746260E-13 |
| x^2 y^5 |  |  | -3.302060E-14 | 7.194010E-13 |
| x^0 y^7 |  |  | 8.598980E-13 | -1.911270E-12 |
| x^8 y^0 | -4.051350E-12 | -7.409250E-11 | -4.856000E-17 | 1.619500E-16 |
| x^6 y^2 | -1.620540E-11 | -2.963700E-10 | 6.881200E-16 | -9.881600E-16 |
| x^4 y^4 | -2.430810E-11 | -4.445550E-10 | -1.383120E-15 | 7.207660E-15 |
| x^2 y^6 | -1.620540E-11 | -2.963700E-10 | 5.466200E-16 | 1.305474E-14 |
| x^0 y^8 | -4.051350E-12 | -7.409250E-11 | 3.919408E-14 | 7.960921E-14 |
| x^8 y^1 |  |  | 5.483440E-18 | 2.640650E-18 |
| x^6 y^3 |  |  | -4.248920E-18 | -4.550950E-17 |
| x^4 y^5 |  |  | 7.089080E-17 | -1.773160E-17 |
| x^2 y^7 |  |  | -2.976970E-16 | 7.934540E-17 |
| x^0 y^9 |  |  | 1.309340E-15 | 1.572090E-15 |
| x^10 y^0 | 3.013510E-14 | 7.608970E-13 | 7.150000E-21 | -8.210000E-21 |
| x^8 y^2 | 1.506755E-13 | 3.804485E-12 | 9.650000E-21 | -4.275000E-20 |
| x^6 y^4 | 3.013510E-13 | 7.608970E-12 | -4.250000E-20 | -4.905000E-19 |
| x^4 y^6 | 3.013510E-13 | 7.608970E-12 | 9.362000E-19 | -3.126000E-19 |
| x^2 y^8 | 1.506755E-13 | 3.804485E-12 | -5.501950E-18 | 1.308500E-19 |
| x^0 y^10 | 3.013510E-14 | 7.608970E-13 | 1.530607E-17 | 8.132427E-18 |
| x^12 y^0 |  | -1.942620E-15 |  | 2.994490E-25 |
| x^10 y^2 |  | -1.165572E-14 |  | 1.796694E-24 |
| x^8 y^4 |  | -2.913930E-14 |  | 4.491735E-24 |
| x^6 y^6 |  | -3.885240E-14 |  | 5.988980E-24 |
| x^4 y^8 |  | -2.913930E-14 |  | 4.491735E-24 |
| x^2 y^10 |  | -1.165572E-14 |  | 1.796694E-24 |
| x^0 y^12 |  | -1.942620E-15 |  | 2.994490E-25 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15.8836 | 2.6366455 | 0 | 0 | decenter first |
| 4 | 0 | -1.7394824 | -2.6366455 | 0 | 0 | decenter first |
| 6 | 0 | -8.9385 | 6.9843071 | 0 | 0 | decenter first |
| 8 | 0 | -29.7832798 | -14.0148065 | 0 | 0 | decenter first |
| 10 | 0 | -49.6803633 | 18.5674115 | 0 | 0 | decenter first |
| 12 | 0 | 142.5137305 | -11.536912 | 0 | 0 | decenter first |
| 14 | 0 | -478.3923 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.86) and (0, -4.86), middle of the stop | 249.1 | mm | 1.0 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (8.63, 0), middle of the stop | 442.8 | mm | 1.0 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.5 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 59.8 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.86), middle of the stop | 34.8 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (8.63, 4.86), middle of the stop | 69.7 | deg | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed B of y^5 z^4 of mirror S4: 1.73316 x 10^-17. Used: 1.77316 x 10^-17. With the printed
  number the upper corners of the picture are blurred by 3 mm and moved by 12 mm, with the changed
  one the picture is a sharp rectangle. No other change of one digit does it as well.
- Printed F-numbers: 3.7 in the height and 3.5 in the width of the panel.
- Check: light from each of the listed points that fills the stop meets on the image within 0.526
  to 2.691 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
