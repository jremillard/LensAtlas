# Folded lens with three freeform mirrors in air, one used twice

- lens: US6120156A/embodiment-3
- source: US6120156A
- example: numerical value embodiment 3
- type: camera lens, folded
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens from three curved mirrors in air. The light meets the first one twice. The mirrors
have no axis of symmetry, only a plane. By Canon, from the patent "Optical element and optical
system having the same".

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
- Stop: surface 1, diameter 4.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.5), (0, -1.5), (2, 0), (2, 1.5), (2, -1.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -9.6590129 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 10.7922759 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.739835 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -5.0450598 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00411288 | 0.00322588 |  | -0.00411288 |
| x^0 y^2 | -0.00486013 | 2.186710E-04 |  | -0.00486013 |
| x^2 y^1 | -3.106560E-06 | 7.794110E-06 | -1.139430E-04 | -3.106560E-06 |
| x^0 y^3 | -1.946480E-04 | -5.961590E-04 | -0.00122418 | -1.946480E-04 |
| x^4 y^0 |  | -8.057720E-06 | -2.032310E-05 |  |
| x^2 y^2 |  | 1.086870E-05 | 2.802170E-05 |  |
| x^0 y^4 |  | -4.234160E-05 | 5.164060E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -15 | 0 | 0 | decenter first |
| 4 | 0 | -2.5882562 | -40.92 | 0 | 0 | decenter first |
| 6 | 0 | 5.2489218 | 127.33 | 0 | 0 | decenter first |
| 8 | 0 | 4.4035535 | -86.41 | 0 | 0 | decenter first |
| 10 | 0 | -8.6282427 | 89.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 1.5) and (0, -1.5) | 1.0 | mm | 0.15 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (2, 0) | 1.3 | mm | 0.066 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The angle of surface 4 is printed 71.41. The places of the surfaces and the law of reflection
  need -71.41, and this is used.
- Field: the patent calls 3.0 and 4.0 degrees half angles. The printed picture of 2 x 2.6 mm
  belongs to 3.0 and 4.0 degrees as whole angles, so half of them is used here.
- The picture is less sharp than those of the other embodiments. With the opposite sign of C04 at
  surface 4 it would be twice as sharp. Nothing proves this, so the printed sign is kept.
- The traced picture measures 1.77 mm along y and 2.50 mm along x, the printed size is 2 and 2.6
  mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.038 to 0.131 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
