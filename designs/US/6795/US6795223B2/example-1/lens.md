# Laser scanner with a freeform prism, 54 degrees

- lens: US6795223B2/example-1
- source: US6795223B2
- example: Example 1, in text.md
- type: laser scanning lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A scanner that paints a picture with a light point. The light of a laser diode goes through a
small plastic prism with free curved faces, is thrown to a tiny moving mirror, comes back into the
same prism and leaves it for the screen. The table runs backwards, from the screen to the laser
diode. By Olympus, from the patent "Scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 9, diameter 1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 4.94 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.6189674 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.9386151 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.6562903 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.7211961 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -3.7453946 | 1.5254 / 56.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.7822527 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.9506554 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.025779 | 7.792200E-04 | -0.022371 | 7.792200E-04 | 7.792200E-04 | 0.033846 | -0.50621 |
| x^0 y^2 | -0.1203 | 0.0077495 | 0.01169 | 0.0077495 | 0.0077495 | 0.029857 | -0.19566 |
| x^2 y^1 | -0.011075 | 0.0037699 | 7.296300E-04 | 0.0037699 | 0.0037699 | -0.0097283 | -0.25991 |
| x^0 y^3 | -0.018153 | -0.0023003 | 6.599400E-04 | -0.0023003 | -0.0023003 | -0.0050879 | -0.0087768 |
| x^4 y^0 | 2.523200E-04 | 3.879500E-04 | 7.945500E-04 | 3.879500E-04 | 3.879500E-04 | -0.0025332 | 0.31809 |
| x^2 y^2 | 0.0076132 | 0.0021619 | 0.0011221 | 0.0021619 | 0.0021619 | -4.677500E-04 | 0.4298 |
| x^0 y^4 | 0.0034561 | 2.174600E-04 | -1.470600E-05 | 2.174600E-04 | 2.174600E-04 | -0.0011206 | 0.026434 |
| x^4 y^1 | 1.987300E-04 | 3.021500E-04 | -9.720800E-04 | 3.021500E-04 | 3.021500E-04 | 0.0022389 |  |
| x^2 y^3 | 2.245400E-04 | 4.714600E-04 | -6.375700E-04 | 4.714600E-04 | 4.714600E-04 | 0.0015076 |  |
| x^0 y^5 | 6.346200E-04 | 5.478800E-05 | -3.991900E-05 | 5.478800E-05 | 5.478800E-05 | -2.649700E-04 |  |
| x^6 y^0 | 1.950900E-06 | -2.244600E-06 | -1.068400E-04 | -2.244600E-06 | -2.244600E-06 | 8.444600E-04 |  |
| x^4 y^2 | -1.185800E-04 | 6.448700E-05 | 3.321700E-04 | 6.448700E-05 | 6.448700E-05 | 0.0016456 |  |
| x^2 y^4 | -2.233700E-04 | 6.027400E-05 | 1.124400E-04 | 6.027400E-05 | 6.027400E-05 | 4.902200E-04 |  |
| x^0 y^6 | -1.040800E-04 | 7.677600E-06 | -2.282200E-06 | 7.677600E-06 | 7.677600E-06 | -2.795900E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.12 | 45.15 | 0 | 0 | decenter first |
| 4 | 0 | -0.5468775 | 28 | 0 | 0 | decenter first |
| 6 | 0 | 2.1818664 | -28 | 0 | 0 | decenter first |
| 8 | 0 | -0.6320621 | 7.03 | 0 | 0 | decenter first |
| 10 | 0 | 0.4245987 | -7.03 | 0 | 0 | decenter first |
| 12 | 0 | -0.8724787 | 21.08 | 0 | 0 | decenter first |
| 14 | 0 | -3.3081957 | 13.68 | 0 | 0 | decenter first |
| 16 | 0 | 0.0339755 | 20.38 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.0040 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field of 54 degrees wide and 42 degrees high comes from tilting the mirror. The table has
  the mirror in its middle position, where only the middle of the screen is seen. So the field
  here is only (0, 0).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
