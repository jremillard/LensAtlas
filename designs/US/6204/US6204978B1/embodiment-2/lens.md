# Folded long lens with 6 freeform mirrors and a doublet, 3.2 x 2.4 degrees

- lens: US6204978B1/embodiment-2
- source: US6204978B1
- example: embodiment 2
- type: telephoto lens
- elements: 4
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 2.0
- wavelength_um: 0.58756
- reading: AI

## Description

A lens from two solid blocks with three curved mirrors inside each, and two round lenses between
them. All mirrors are tilted and have no axis of symmetry, only a plane. Together the picture is
sharp in all directions, although each mirror alone bends light more strongly in one direction
than in the other. By Canon, from the patent "Optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 10, diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.6), (0, -1.6), (1.2, 0), (1.2, 1.6), (1.2,
  -1.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8 | 1.51633 / 64.15 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | -9.397235 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 6.13 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | -7.517541 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -0.1 | air | surface 5 in the patent |
| 10 | sphere | infinity | -20.96 | air | stop, surface 6 in the patent |
| 11 | sphere | 16.14 | -1.54 | 1.64208 / 34.65 | surface 7 in the patent |
| 12 | sphere | -6.551 | -0.22 | air | surface 8 in the patent |
| 13 | sphere | -7.464 | -1.8 | 1.71144 / 47.51 | surface 9 in the patent |
| 14 | sphere | 9.653 | -38.34 | air | surface 10 in the patent |
| 15 | sphere | infinity | -8 | 1.51633 / 64.15 | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | off-axis conic | infinity | 9.4066319 | mirror | mirror inside the prism, surface 12 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | off-axis conic | infinity | -7.67 | mirror | mirror inside the prism, surface 13 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | off-axis conic | infinity | 7.517541 | mirror | mirror inside the prism, surface 14 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 10.16 | air | surface 15 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|
| a | 6.81549 | 19.8526 | 56.278 | -15.2794 | 8.05019 | 16.8072 |
| b | -7.89043 | 42.4091 | 13.4461 | 8.45017 | 8.08126 | 19.3389 |
| t (deg) | 60 | -40 | 20 | 20 | -40 | 27.0591 |
| x^2 y^1 | 0.00263704 | 0.00212196 | 0.00668979 | 0.00138022 | 0.00311193 | 1.464230E-04 |
| x^0 y^3 | 7.420250E-04 | 1.526790E-05 | 2.982480E-04 | -3.416410E-04 | 0.00159993 | 1.615690E-04 |
| x^4 y^0 | 4.495920E-04 | 1.162370E-04 | 3.355770E-04 | -4.601220E-04 | -0.00421818 | -8.379940E-06 |
| x^2 y^2 | -6.644640E-04 | -2.886380E-04 | -3.297230E-04 | -1.997780E-05 | -0.00231826 | -1.072290E-04 |
| x^0 y^4 | 2.702180E-04 | 1.157570E-05 | 2.174740E-04 | 6.660190E-05 | 8.300490E-04 | 5.902130E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 4 | 0 | -3.4223493 | 20 | 0 | 0 | decenter first |
| 6 | 0 | -5.14 | 20 | 0 | 0 | decenter first |
| 8 | 0 | -2.7361611 | -20 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 20 | 0 | 0 | decenter first |
| 18 | 0 | -3.4189291 | -20 | 0 | 0 | decenter first |
| 20 | 0 | -6.43 | -20 | 0 | 0 | decenter first |
| 22 | 0 | -2.7361611 | 20 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.007 to 0.023 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
