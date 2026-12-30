# Lens with a curved mirror for a thin rear-projection television, example 4

- lens: US6690517B2/example-4
- source: US6690517B2
- example: Example 4
- type: projection
- elements: 13
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a thin rear-projection television. A panel of 17 x 9.6 mm is pictured on a screen of
about 691 x 391 mm. A lens with 13 pieces of glass or plastic throws the light onto a flat mirror,
which turns it towards a curved mirror. The curved mirror bends outwards, so it widens the
picture, and its shape has no axis of symmetry. It also straightens the picture, which arrives on
the screen from below. A last flat mirror folds the way once more. By Minolta, from the patent
"Tilt projection optical system".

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
- The patent gives the place (XDE, YDE, ZDE) and the tilts (ADE, BDE, CDE) of the groups in the
  axes of its surface 1. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes C(m,n) for the coefficient of x^m y^n.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 9.842 from surface 1.
- Stop: surface 16, diameter 21.67.
- Aperture: 21.67 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.8), (0, -4.8), (4.25, 4.8), (4.25, 0),
  (4.25, -4.8), (8.5, 4.8), (8.5, 0), (8.5, -4.8).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 39, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35 | 1.5168 / 64.199 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 3.34 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -131.104 | 11.729 | 1.7985 / 22.6 | surface 3 in the patent |
| 5 | sphere | -64.802 | 0.876 | air | surface 4 in the patent |
| 6 | sphere | 76.511 | 6.57 | 1.7985 / 22.6 | surface 5 in the patent |
| 7 | sphere | -199.49 | 34.2374319 | air | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -60.723 | 1.411 | 1.8466 / 23.82 | surface 7 in the patent |
| 10 | sphere | 32.893 | 4.823 | 1.48749 / 70.447 | surface 8 in the patent |
| 11 | sphere | -84.43 | 1.167 | air | surface 9 in the patent |
| 12 | sphere | 82.154 | 5.596 | 1.78001 / 47.581 | surface 10 in the patent |
| 13 | sphere | -24.747 | 1.676 | 1.7985 / 22.6 | surface 11 in the patent |
| 14 | sphere | 3481.36 | 0.148 | air | surface 12 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 50.901 | air | stop, surface 13 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -234.348 | 12.921 | 1.84418 / 40.533 | surface 14 in the patent |
| 19 | sphere | -65.833 | 1.055 | air | surface 15 in the patent |
| 20 | sphere | 67.991 | 10.051 | 1.84919 / 34.478 | surface 16 in the patent |
| 21 | sphere | 43883.56 | 1.29 | air | surface 17 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | 49.74 | 11.579 | 1.85 / 40.04 | surface 18 in the patent |
| 24 | sphere | 50.385 | 6.406 | air | surface 19 in the patent |
| 25 | sphere | 841.039 | 1.793 | 1.69158 / 43.507 | surface 20 in the patent |
| 26 | sphere | 30.97 | 15.466 | air | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | -28.663 | 1.936 | 1.4914 / 59.927 | surface 22 in the patent |
| 29 | even asphere | -50.357 | 1.944 | air | surface 23 in the patent |
| 30 | sphere | -67.304 | 1.875 | 1.4914 / 59.927 | surface 24 in the patent |
| 31 | even asphere | 308.76 | 35 | air | surface 25 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | -98.4674477 | mirror | flat mirror, surface 26 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | -90.211 | 18.3605326 | mirror | curved mirror, surface 27 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | -194.7779176 | mirror | flat mirror, surface 28 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 29 | 0 | 4.806040E-06 | 1.913200E-09 |
| 31 | 0 | -5.180800E-06 | 4.999610E-10 |

| term | surface 35 |
|---|---|
| K | -1.1662 |
| x^2 y^0 | 0.0025207 |
| x^0 y^2 | -0.0018136 |
| x^2 y^1 | -2.332900E-05 |
| x^0 y^3 | 9.065500E-05 |
| x^4 y^0 | 3.358100E-07 |
| x^2 y^2 | 4.232200E-07 |
| x^0 y^4 | -1.462500E-06 |
| x^4 y^1 | -2.619000E-09 |
| x^2 y^3 | 5.988800E-10 |
| x^0 y^5 | 1.400800E-08 |
| x^6 y^0 | -3.877400E-11 |
| x^4 y^2 | 3.730300E-12 |
| x^2 y^4 | -2.050300E-11 |
| x^0 y^6 | -5.965500E-11 |
| x^6 y^1 | 5.468100E-13 |
| x^4 y^3 | -2.637800E-13 |
| x^2 y^5 | -4.732400E-14 |
| x^0 y^7 | 2.943800E-14 |
| x^8 y^0 | 8.708000E-16 |
| x^6 y^2 | -3.744700E-15 |
| x^4 y^4 | 3.375800E-15 |
| x^2 y^6 | 6.579500E-16 |
| x^0 y^8 | 3.332800E-16 |
| x^6 y^3 | 1.085900E-17 |
| x^4 y^5 | -8.959700E-18 |
| x^4 y^6 | -1.769200E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.292 | 0.393 | 0 | 0 | decenter first |
| 8 | 0 | 0.7033772 | -0.393 | 0 | 0 | decenter first |
| 15 | 0 | -0.843 | 0 | 0 | 0 | decenter first |
| 17 | 0 | 1.105 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.1775 | 0 | 0 | 0 | decenter first |
| 27 | 0 | -0.1175 | 0 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 34 | -98.4674477 | -30.484 | 21.9249056 | 42.8512811 | -15.309166 | decenter first |
| 36 | 0 | 548.8793305 | -17.078 | 0 | 0 | decenter first |
| 38 | 0 | -169.3420526 | 1.191 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 1 | printed | place of the last surface in the table |
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.8) and (0, -4.8), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- Check: light from each of the listed points that fills the stop meets on the image within 0.179
  to 0.531 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
