# Four curved mirrors for a rear-projection television 20 cm thin, example 1

- lens: US6779897B2/example-1
- source: US6779897B2
- example: Example 1
- type: projection
- elements: 0
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a very thin rear-projection television, without any lens. A panel of 15.5 x 8.72 mm
is pictured on a screen of 122 x 68 cm. Four curved mirrors do all the work, and a flat one folds
the way to the screen. The light meets the screen at a steep slant, at 52.1 degrees in the middle.
That would give a slanted and blurred picture, but the mirrors have shapes without an axis of
symmetry that correct it. The whole system is 202.4 mm thick. By Minolta, from the patent "Oblique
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹², with c =
  1/radius.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 5, diameter 17.8.
- Aperture: 17.8 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 65.2186 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -116.8497312 | -58.6915822 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -58.705 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -135.8326542 | 114.7144898 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 134.3363783 | -157.2507743 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 166.8056714 | 159.6721215 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.167410E-07 | -5.218150E-10 | 1.026860E-12 | -2.001420E-15 | 1.172760E-18 |

| term | surface 9 | surface 11 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.00507015 | -0.00698217 |
| x^0 y^2 | -0.00741333 | 0.0435314 |
| x^2 y^1 | -8.652370E-06 | 4.700940E-04 |
| x^0 y^3 | -4.061750E-05 | 0.00123693 |
| x^4 y^0 | 2.278135E-07 | 3.922170E-06 |
| x^2 y^2 | -7.491000E-07 | 1.093654E-05 |
| x^0 y^4 | -2.842895E-07 | 1.072130E-05 |
| x^4 y^1 | -2.082210E-09 | 3.088250E-08 |
| x^2 y^3 | -1.885950E-08 | 4.736270E-08 |
| x^0 y^5 | 2.153480E-09 | -4.575180E-08 |
| x^6 y^0 | -3.902995E-10 | -1.573164E-09 |
| x^4 y^2 | -7.481385E-10 | -1.206513E-09 |
| x^2 y^4 | -3.565885E-10 | -6.441337E-10 |
| x^0 y^6 | -3.078800E-12 | -1.661134E-09 |
| x^6 y^1 | -2.290030E-11 | -4.880640E-11 |
| x^4 y^3 | -2.412170E-11 | -1.429780E-11 |
| x^2 y^5 | -5.411090E-12 | -1.208400E-12 |
| x^0 y^7 | -1.115850E-12 | -1.230540E-11 |
| x^8 y^0 | 6.109400E-16 | 7.154554E-14 |
| x^6 y^2 | -4.973211E-13 | -5.618294E-13 |
| x^4 y^4 | -3.324856E-13 | 9.387994E-14 |
| x^2 y^6 | -6.183338E-14 | 1.202936E-13 |
| x^0 y^8 | -1.652817E-14 | -2.006586E-14 |
| x^8 y^1 | 8.966570E-17 | 1.367690E-15 |
| x^6 y^3 | -4.743850E-15 | -2.578050E-15 |
| x^4 y^5 | -2.114590E-15 | 2.115130E-15 |
| x^2 y^7 | -4.147940E-16 | 1.247180E-15 |
| x^0 y^9 | -1.000000E-16 | 1.823260E-16 |
| x^10 y^0 | 5.919260E-19 | -8.560430E-19 |
| x^8 y^2 | 3.004430E-19 | 7.734370E-18 |
| x^6 y^4 | -1.675217E-17 | -2.201470E-18 |
| x^4 y^6 | -5.141580E-18 | 9.355070E-18 |
| x^2 y^8 | -1.210955E-18 | 4.292130E-18 |
| x^0 y^10 | -2.379050E-19 | 8.205740E-19 |
| x^12 y^0 |  | -3.578340E-24 |
| x^10 y^2 |  | -2.147004E-23 |
| x^8 y^4 |  | -5.367510E-23 |
| x^6 y^6 |  | -7.156680E-23 |
| x^4 y^8 |  | -5.367510E-23 |
| x^2 y^10 |  | -2.147004E-23 |
| x^0 y^12 |  | -3.578340E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.4793 | -4.8069402 | 0 | 0 | decenter first |
| 4 | 0 | -15.1141916 | 4.8069402 | 0 | 0 | decenter first |
| 6 | 0 | 9.7272 | 1.5529566 | 0 | 0 | decenter first |
| 8 | 0 | 16.6062638 | -6.8661755 | 0 | 0 | decenter first |
| 10 | 0 | 26.5309648 | 26.5304973 | 0 | 0 | decenter first |
| 12 | 0 | 45.2816847 | -21.2172784 | 0 | 0 | decenter first |
| 14 | 0 | -547.8375 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.36) and (0, -4.36), middle of the stop | 342.4 | mm | 1.0 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (7.75, 0), middle of the stop | 608.8 | mm | 1.1 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.5 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 52.1 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.36), middle of the stop | 24.0 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (7.75, 4.36), middle of the stop | 67.3 | deg | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed F-numbers: 3.5 in the height and 3.4 in the width of the panel.
- The patent also names examples 1-b and 1-c. They are the same mirrors with the flat mirror and
  the screen at other places, and their places are not printed.
- Check: light from each of the listed points that fills the stop meets on the image within 0.528
  to 1.040 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
