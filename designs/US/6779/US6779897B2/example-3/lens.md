# Four curved mirrors for a rear-projection television 20 cm thin, example 3

- lens: US6779897B2/example-3
- source: US6779897B2
- example: Example 3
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
is pictured on a screen of 111 x 62 cm. Four curved mirrors do all the work, and a flat one folds
the way to the screen. The light meets the screen at a steep slant, at 50.7 degrees in the middle.
That would give a slanted and blurred picture, but the mirrors have shapes without an axis of
symmetry that correct it. The whole system is 200 mm thick. By Minolta, from the patent "Oblique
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
- Stop: surface 5, diameter 25.6.
- Aperture: 25.6 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 81.6282 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -127.9754287 | -65.4244904 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -42.9522 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -147.4056604 | 104.6387942 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 119.1469081 | -146.9296516 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 170.0680272 | 150.0916949 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.909030E-09 | 1.953610E-12 | -4.949630E-15 | 3.528550E-18 | 0 |
| 7 | 0 | -4.940510E-07 | 1.333870E-10 | -1.434020E-13 | -5.163040E-17 | 3.827080E-20 |

| term | surface 9 | surface 11 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.00437752 | -0.00694508 |
| x^0 y^2 | -0.00785975 | 0.0428053 |
| x^2 y^1 | 2.255560E-05 | 4.590220E-04 |
| x^0 y^3 | -5.591860E-05 | 0.00122611 |
| x^4 y^0 | -7.747730E-08 | 4.055780E-06 |
| x^2 y^2 | -5.598296E-07 | 1.091911E-05 |
| x^0 y^4 | -6.102358E-07 | 1.070575E-05 |
| x^4 y^1 | -2.034770E-08 | 3.187430E-08 |
| x^2 y^3 | -2.362700E-08 | 4.802750E-08 |
| x^0 y^5 | -5.120960E-10 | -4.552020E-08 |
| x^6 y^0 | -6.286415E-10 | -1.596051E-09 |
| x^4 y^2 | -1.033927E-09 | -1.240981E-09 |
| x^2 y^4 | -4.144085E-10 | -6.454197E-10 |
| x^0 y^6 | -1.730760E-11 | -1.661251E-09 |
| x^6 y^1 | -3.829870E-11 | -4.929420E-11 |
| x^4 y^3 | -2.579650E-11 | -1.452600E-11 |
| x^2 y^5 | -5.547100E-12 | -1.245030E-12 |
| x^0 y^7 | -1.269120E-12 | -1.230940E-11 |
| x^8 y^0 | -4.525714E-14 | 6.573089E-14 |
| x^6 y^2 | -8.141306E-13 | -5.540914E-13 |
| x^4 y^4 | -3.572398E-13 | 9.597144E-14 |
| x^2 y^6 | -6.776166E-14 | 1.205836E-13 |
| x^0 y^8 | -1.812184E-14 | -1.998791E-14 |
| x^8 y^1 | -3.348890E-16 | 1.370890E-15 |
| x^6 y^3 | -7.460510E-15 | -2.440350E-15 |
| x^4 y^5 | -2.581910E-15 | 2.123320E-15 |
| x^2 y^7 | -5.257680E-16 | 1.247830E-15 |
| x^0 y^9 | -1.081310E-16 | 1.822450E-16 |
| x^10 y^0 | 6.920565E-18 | -2.184710E-19 |
| x^8 y^2 | -7.252725E-19 | 7.873725E-18 |
| x^6 y^4 | -2.539894E-17 | -1.752070E-18 |
| x^4 y^6 | -7.893395E-18 | 9.287890E-18 |
| x^2 y^8 | -1.829753E-18 | 4.269995E-18 |
| x^0 y^10 | -2.754895E-19 | 8.153790E-19 |
| x^12 y^0 |  | -3.478880E-24 |
| x^10 y^2 |  | -2.087328E-23 |
| x^8 y^4 |  | -5.218320E-23 |
| x^6 y^6 |  | -6.957760E-23 |
| x^4 y^8 |  | -5.218320E-23 |
| x^2 y^10 |  | -2.087328E-23 |
| x^0 y^12 |  | -3.478880E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -16.6934 | 1.1173495 | 0 | 0 | decenter first |
| 4 | 0 | -11.0844978 | -1.1173495 | 0 | 0 | decenter first |
| 6 | 0 | 14.247 | 0.6073733 | 0 | 0 | decenter first |
| 8 | 0 | 3.206 | -2.0456267 | 0 | 0 | decenter first |
| 10 | 0 | 13.1013063 | 22.390615 | 0 | 0 | decenter first |
| 12 | 0 | 58.2716647 | -20.9523615 | 0 | 0 | decenter first |
| 14 | 0 | -532.106 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.36) and (0, -4.36), middle of the stop | 311.3 | mm | 1.0 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (7.75, 0), middle of the stop | 553.5 | mm | 1.0 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.5 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 50.7 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.36), middle of the stop | 24.3 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (7.75, 4.36), middle of the stop | 65.7 | deg | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed F-numbers: 2.6 in the height and 2.5 in the width of the panel.
- Check: light from each of the listed points that fills the stop meets on the image within 0.600
  to 1.749 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
