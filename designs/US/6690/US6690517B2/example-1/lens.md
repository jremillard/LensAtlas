# Lens with a curved mirror for a thin rear-projection television, example 1

- lens: US6690517B2/example-1
- source: US6690517B2
- example: Example 1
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
about 825 x 467 mm. A lens with 13 pieces of glass or plastic throws the light onto a flat mirror,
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹² + A14 r¹⁴, with c =
  1/radius.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 9.614 from surface 1.
- Stop: surface 13, diameter 22.352.
- Aperture: 22.352 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.8), (0, -4.8), (4.25, 4.8), (4.25, 0),
  (4.25, -4.8), (8.5, 4.8), (8.5, 0), (8.5, -4.8).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36 | 1.80518 / 25.432 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 5 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 389.137 | 6 | 1.84666 / 23.823 | surface 3 in the patent |
| 5 | sphere | -92.289 | 34.944 | air | surface 4 in the patent |
| 6 | sphere | 32.501 | 10 | 1.4931 / 83.576 | surface 5 in the patent |
| 7 | sphere | -251.781 | 0.2 | air | surface 6 in the patent |
| 8 | sphere | 38.432 | 5 | 1.4927 / 57.491 | surface 7 in the patent |
| 9 | even asphere | 26.462 | 8.184 | air | surface 8 in the patent |
| 10 | sphere | -59.813 | 5 | 1.80518 / 25.432 | surface 9 in the patent |
| 11 | sphere | 20.208 | 9 | 1.7545 / 51.572 | surface 10 in the patent |
| 12 | sphere | -79.475 | 2.499 | air | surface 11 in the patent |
| 13 | sphere | infinity | 5 | air | stop, surface 12 in the patent |
| 14 | sphere | -25.32 | 3 | 1.80518 / 25.432 | surface 13 in the patent |
| 15 | sphere | -34.917 | 30.471 | air | surface 14 in the patent |
| 16 | sphere | -1766.064 | 9 | 1.80518 / 25.432 | surface 15 in the patent |
| 17 | sphere | -60.027 | 19.059 | air | surface 16 in the patent |
| 18 | sphere | 68.326 | 6 | 1.85 / 40.038 | surface 17 in the patent |
| 19 | sphere | 152.914 | 0.2 | air | surface 18 in the patent |
| 20 | sphere | 41.251 | 8 | 1.68893 / 31.159 | surface 19 in the patent |
| 21 | sphere | 45.804 | 10 | 1.7545 / 51.572 | surface 20 in the patent |
| 22 | sphere | 25.796 | 15.276 | air | surface 21 in the patent |
| 23 | sphere | -28.893 | 3.5 | 1.80518 / 25.432 | surface 22 in the patent |
| 24 | sphere | 160.726 | 2.627 | air | surface 23 in the patent |
| 25 | sphere | 388.18 | 6.5 | 1.4927 / 57.491 | surface 24 in the patent |
| 26 | even asphere | -90.786 | 29.999 | air | surface 25 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | -115.2584053 | mirror | flat mirror, surface 26 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 193 | mirror | curved mirror, surface 27 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | -230 | mirror | flat mirror, surface 28 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | 3.239620E-06 | 6.618950E-09 | -2.043680E-11 | 3.488040E-13 | -1.498730E-15 | 2.926380E-18 |
| 26 | 0 | -1.565120E-06 | -2.022910E-09 | 3.946820E-12 | -1.248460E-14 | 1.860230E-17 | -1.109460E-20 |

| term | surface 30 |
|---|---|
| K | 0 |
| x^0 y^1 | -0.0094352 |
| x^2 y^0 | -0.0026872 |
| x^0 y^2 | -0.0023468 |
| x^2 y^1 | 9.504200E-06 |
| x^0 y^3 | -5.103000E-06 |
| x^4 y^0 | 1.821800E-07 |
| x^2 y^2 | -9.230200E-08 |
| x^0 y^4 | 1.890300E-07 |
| x^4 y^1 | -3.445000E-09 |
| x^2 y^3 | 8.982400E-09 |
| x^0 y^5 | 9.369200E-10 |
| x^6 y^0 | -1.595800E-11 |
| x^4 y^2 | 8.775500E-11 |
| x^2 y^4 | -1.777400E-10 |
| x^0 y^6 | -4.466000E-11 |
| x^6 y^1 | 4.180800E-13 |
| x^4 y^3 | -2.410800E-12 |
| x^2 y^5 | 1.697500E-12 |
| x^0 y^7 | 3.918800E-13 |
| x^8 y^0 | 7.558200E-16 |
| x^6 y^2 | -5.513800E-15 |
| x^4 y^4 | 3.606900E-14 |
| x^2 y^6 | -1.055100E-14 |
| x^0 y^8 | -5.655700E-16 |
| x^8 y^1 | -2.119700E-17 |
| x^6 y^3 | 5.087100E-17 |
| x^4 y^5 | -2.652800E-16 |
| x^2 y^7 | 5.223300E-17 |
| x^0 y^9 | -1.005000E-17 |
| x^10 y^0 | 5.333500E-21 |
| x^8 y^2 | 1.370600E-19 |
| x^6 y^4 | -2.264600E-19 |
| x^4 y^6 | 7.722500E-19 |
| x^2 y^8 | -1.494300E-19 |
| x^0 y^10 | 4.404900E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.377 | 0 | 0 | 0 | decenter first |
| 27 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 29 | -115.2584053 | 0 | 0 | 45 | 0 | decenter first |
| 31 | 0 | 250 | 0 | 0 | 0 | decenter first |
| 33 | 0 | 100 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 14.2 | printed | place of the last surface in the table |
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.8) and (0, -4.8), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- The whole picture lies 10.9 mm higher than the printed place of the last plane. That place is
  given in whole numbers (350 mm above the axis of the lens), so it is probably rounded. The
  tolerance of y_mid allows for this.
- Check: light from each of the listed points that fills the stop meets on the image within 0.272
  to 0.713 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
