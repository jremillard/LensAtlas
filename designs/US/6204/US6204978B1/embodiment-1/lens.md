# Folded long lens from three blocks with 9 freeform mirrors, 3.2 x 2.4 degrees

- lens: US6204978B1/embodiment-1
- source: US6204978B1
- example: embodiment 1
- type: telephoto lens
- elements: 3
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 2.0
- wavelength_um: 0.58756
- reading: AI

## Description

A lens from three solid blocks with three curved mirrors inside each. All mirrors are tilted and
have no axis of symmetry, only a plane. Together the picture is sharp in all directions, although
each mirror alone bends light more strongly in one direction than in the other. By Canon, from the
patent "Optical system".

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
- Image: surface 29, plane.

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
| 10 | sphere | infinity | -3 | air | stop, surface 6 in the patent |
| 11 | sphere | infinity | -8 | 1.51633 / 64.15 | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | off-axis conic | infinity | 9.2374002 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | off-axis conic | infinity | -7.07 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | off-axis conic | infinity | 7.3910363 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 8.65 | air | surface 11 in the patent |
| 20 | sphere | infinity | 8 | 1.51633 / 64.15 | surface 12 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | off-axis conic | infinity | -9.397235 | mirror | mirror inside the prism, surface 13 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | off-axis conic | infinity | 7.66 | mirror | mirror inside the prism, surface 14 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | off-axis conic | infinity | -7.517541 | mirror | mirror inside the prism, surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | -10.16 | air | surface 16 in the patent |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 13 | surface 15 | surface 17 | surface 22 | surface 24 | surface 26 |
|---|---|---|---|---|---|---|---|---|---|
| a | 6.81549 | 19.8526 | 56.278 | 10.8024 | -48.4902 | 17.2054 | 15.2794 | -8.05019 | -16.8072 |
| b | -7.89043 | 42.4091 | 13.4461 | -42.53 | 5.87721 | 197.489 | -8.45017 | -8.08126 | -19.3389 |
| t (deg) | 60 | -40 | 20 | -22.5 | 45 | -22.5 | 20 | -40 | 27.0591 |
| x^2 y^1 | 0.00271209 | -3.393230E-04 | -0.0063873 | -0.0011112 | 0.00627055 | 0.00207271 | 0.00223683 | 0.00255688 | 1.866170E-05 |
| x^0 y^3 | 7.168450E-04 | -8.988490E-05 | 0.00183683 | 1.821960E-04 | 3.482400E-04 | 1.641410E-04 | -1.266820E-04 | 0.0015814 | 2.115540E-04 |
| x^4 y^0 | 1.503120E-05 | -5.600430E-05 | -3.593410E-05 | -6.479780E-05 | -0.00139629 | -6.508630E-05 | 6.218660E-04 | 0.00137863 | 1.682420E-05 |
| x^2 y^2 | -1.341480E-04 | -2.071500E-04 | -0.00176026 | -4.908960E-05 | 0.00179446 | -1.857380E-04 | 1.911050E-04 | -9.377360E-04 | -2.572480E-05 |
| x^0 y^4 | 2.108440E-04 | 2.603190E-05 | 1.575800E-04 | 4.255810E-04 | -2.155370E-04 | -1.529120E-05 | -1.102540E-04 | -9.640420E-04 | -3.629550E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 4 | 0 | -3.4223493 | 20 | 0 | 0 | decenter first |
| 6 | 0 | -5.14 | 20 | 0 | 0 | decenter first |
| 8 | 0 | -2.7361611 | -20 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 14 | 0 | -3.8262564 | -22.5 | 0 | 0 | decenter first |
| 16 | 0 | -7.07 | -22.5 | 0 | 0 | decenter first |
| 18 | 0 | -3.0614675 | 22.5 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 23 | 0 | -3.4223493 | 20 | 0 | 0 | decenter first |
| 25 | 0 | -6.43 | 20 | 0 | 0 | decenter first |
| 27 | 0 | -2.7361611 | -20 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The a of surface 15 is printed 1.68072e+01 and used as -1.68072e+01. The same mirror in
  embodiment 2, seen from the other side, has two numbers of equal sign, and with the minus sign
  the picture is sharp to 0.03 mm instead of 10 mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.027 to 0.039 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
