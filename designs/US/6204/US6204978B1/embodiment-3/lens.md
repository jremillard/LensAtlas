# Lens with two freeform mirrors and a cemented doublet, 13 x 10 degrees

- lens: US6204978B1/embodiment-3
- source: US6204978B1
- example: embodiment 3
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 8.2
- wavelength_um: 0.58756
- reading: AI

## Description

A curved mirror, a cemented pair of round lenses, and a second curved mirror. All mirrors are
tilted and have no axis of symmetry, only a plane. Together the picture is sharp in all
directions, although each mirror alone bends light more strongly in one direction than in the
other. By Canon, from the patent "Optical system".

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
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 1.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 6.6), (0, -6.6), (4.9, 0), (4.9, 6.6), (4.9,
  -6.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -9.8390243 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -4.647 | -1.6620766 | 1.74678 / 31.25 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -2.42 | -2.1954483 | 1.50577 / 68.41 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 4.532 | -11.0838439 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 7.2832736 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 11 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.04 | 0.0402419 |
| x^0 y^2 | -0.018975 | 0.0408507 |
| x^2 y^1 | 0.00194211 | -0.0014939 |
| x^0 y^3 | -0.00151026 | 0.00158961 |
| x^4 y^0 | 7.318180E-05 | 1.333640E-04 |
| x^2 y^2 | -4.852210E-04 | -1.190890E-04 |
| x^0 y^4 | -1.583650E-05 | 2.043230E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 4 | 0 | -5.68169 | -30 | 0 | 0 | decenter first |
| 6 | 0 | -0.0011989 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 0.0026279 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -0.0022193 | 30 | 0 | 0 | decenter first |
| 12 | 0 | -4.205 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- In the text of the patent the coefficients of this table are out of order: names and numbers do
  not stand side by side. Both ways to put them together were traced for every surface. Only one
  gives a sharp picture, and it is used.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.006 to 0.012 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
