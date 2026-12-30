# Four curved mirrors for a rear-projection television 20 cm thin, example 2

- lens: US6779897B2/example-2
- source: US6779897B2
- example: Example 2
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
the way to the screen. The light meets the screen at a steep slant, at 50.9 degrees in the middle.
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
- Stop: surface 5, diameter 29.
- Aperture: 29 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 95.4561 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -137.8169791 | -67.4554214 | mirror | curved mirror, surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -43.2321 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -146.0493647 | 108.3258948 | mirror | curved mirror, surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 126.7748479 | -149.4990321 | mirror | curved mirror, surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 169.6352841 | 146.9153769 | mirror | curved mirror, surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.033580E-09 | -1.390520E-12 | 6.222460E-16 | -1.502630E-19 | 0 |
| 7 | 0 | -4.619690E-07 | 5.139320E-10 | -1.066770E-12 | 1.047510E-15 | -4.529490E-19 |

| term | surface 9 | surface 11 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.00273509 | -0.00690051 |
| x^0 y^2 | -0.00677427 | 0.0433336 |
| x^2 y^1 | 5.657850E-05 | 4.568270E-04 |
| x^0 y^3 | -4.686040E-05 | 0.00123194 |
| x^4 y^0 | -6.010324E-07 | 4.141560E-06 |
| x^2 y^2 | -2.627678E-07 | 1.087694E-05 |
| x^0 y^4 | -4.556214E-07 | 1.071955E-05 |
| x^4 y^1 | -3.943130E-08 | 3.526160E-08 |
| x^2 y^3 | -2.183170E-08 | 4.777830E-08 |
| x^0 y^5 | 1.290130E-09 | -4.563770E-08 |
| x^6 y^0 | -6.735822E-10 | -1.588119E-09 |
| x^4 y^2 | -1.076471E-09 | -1.198291E-09 |
| x^2 y^4 | -3.769636E-10 | -6.442558E-10 |
| x^0 y^6 | -4.437400E-12 | -1.660969E-09 |
| x^6 y^1 | -3.603080E-11 | -4.938250E-11 |
| x^4 y^3 | -2.181720E-11 | -1.446210E-11 |
| x^2 y^5 | -5.306380E-12 | -1.235890E-12 |
| x^0 y^7 | -1.181820E-12 | -1.230670E-11 |
| x^8 y^0 | -7.416273E-14 | 6.265684E-14 |
| x^6 y^2 | -6.175863E-13 | -5.604064E-13 |
| x^4 y^4 | -3.231690E-13 | 9.399144E-14 |
| x^2 y^6 | -6.420002E-14 | 1.204876E-13 |
| x^0 y^8 | -1.711423E-14 | -2.003566E-14 |
| x^8 y^1 | 2.282150E-15 | 1.312180E-15 |
| x^6 y^3 | -4.897800E-15 | -2.512800E-15 |
| x^4 y^5 | -2.628830E-15 | 2.119870E-15 |
| x^2 y^7 | -4.500280E-16 | 1.247380E-15 |
| x^0 y^9 | -1.011500E-16 | 1.823670E-16 |
| x^10 y^0 | 5.400809E-17 | -6.368780E-19 |
| x^8 y^2 | 1.557907E-17 | 7.805040E-18 |
| x^6 y^4 | -1.545415E-17 | -2.025610E-18 |
| x^4 y^6 | -8.600490E-18 | 9.341870E-18 |
| x^2 y^8 | -1.347535E-18 | 4.274100E-18 |
| x^0 y^10 | -2.444640E-19 | 8.183900E-19 |
| x^12 y^0 |  | -3.510730E-24 |
| x^10 y^2 |  | -2.106438E-23 |
| x^8 y^4 |  | -5.266095E-23 |
| x^6 y^6 |  | -7.021460E-23 |
| x^4 y^8 |  | -5.266095E-23 |
| x^2 y^10 |  | -2.106438E-23 |
| x^0 y^12 |  | -3.510730E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -17.9518 | -0.1375096 | 0 | 0 | decenter first |
| 4 | 0 | 0.3636936 | 0.1375096 | 0 | 0 | decenter first |
| 6 | 0 | 3.2821 | -1.1803621 | 0 | 0 | decenter first |
| 8 | 0 | 4.5829863 | 2.974031 | 0 | 0 | decenter first |
| 10 | 0 | -2.2050471 | 20.3779828 | 0 | 0 | decenter first |
| 12 | 0 | 65.4628025 | -22.1716517 | 0 | 0 | decenter first |
| 14 | 0 | -540.0081 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half height of the picture on the screen | object points (0, 4.36) and (0, -4.36), middle of the stop | 311.3 | mm | 2.7 | printed | TABLE 1 |
| x1 | half width of the picture on the screen | object point (7.75, 0), middle of the stop | 553.5 | mm | 1.4 | printed | TABLE 1 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 0.6 | printed | place of the screen in the table |
| angle_mid | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 50.9 | deg | 0.1 | printed | TABLE 1 |
| angle_low | angle between the light and the normal of the screen, lower end of the picture | object point (0, -4.36), middle of the stop | 24.7 | deg | 0.1 | printed | TABLE 1 |
| angle_high | angle between the light and the normal of the screen, upper corners of the picture | object point (7.75, 4.36), middle of the stop | 65.8 | deg | 0.18 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The head of the table of the screen (TABLE 18) says "Example 1". It is the screen of example 2:
  with it the middle of the picture lies within 0.5 mm of its place.
- Printed F-numbers: 2.5 in the height and 2.5 in the width of the panel.
- Check: light from each of the listed points that fills the stop meets on the image within 0.853
  to 2.189 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
