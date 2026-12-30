# Camera lens with a tele converter 1.38x from two freeform mirrors

- lens: US5973858A/embodiment-2
- source: US5973858A
- example: numerical embodiment 2, converter with the master lens
- type: camera lens, folded
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 12.1
- wavelength_um: 0.58756
- reading: AI

## Description

A converter with two curved mirrors inside a solid block, in front of an ordinary camera lens with
four elements (the master lens of the patent). It makes the picture of the main lens larger. The
mirrors are tilted and have no axis of symmetry, only a plane. By Canon, from the patent
"Reflecting optical system and optical apparatus".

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
- Stop: surface 8, diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.3), (0, -7.3), (9.7, 0), (9.7, 7.3), (9.7,
  -7.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 5 | 1.51633 / 64.15 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -4.9497475 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.1213203 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1 | air | surface 4 in the patent |
| 8 | sphere | infinity | 1.5 | air | stop, surface 5 in the patent |
| 9 | sphere | 4.773 | 1.8 | 1.7725 / 49.6 | surface 6 in the patent |
| 10 | sphere | -24.372 | 0.9 | air | surface 7 in the patent |
| 11 | sphere | -6.775 | 0.5 | 1.80518 / 25.43 | surface 8 in the patent |
| 12 | sphere | 4.878 | 1 | air | surface 9 in the patent |
| 13 | sphere | -10.322 | 2 | 1.804 / 46.57 | surface 10 in the patent |
| 14 | sphere | -6.419 | 0.2 | air | surface 11 in the patent |
| 15 | sphere | 10.815 | 2.2 | 1.7725 / 49.6 | surface 12 in the patent |
| 16 | sphere | -37.758 | 1 | air | surface 13 in the patent |
| 17 | sphere | infinity | 4 | 1.51633 / 64.15 | surface 14 in the patent |
| 18 | sphere | infinity | 2.04 | air | surface 15 in the patent |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0229738 | -0.00224803 | -0.00313663 | 0.0296049 |
| x^0 y^2 | 0.0183511 | -0.00259648 | -0.00405369 | 0.017877 |
| x^2 y^1 | 0.00129194 | 6.290630E-04 | 0.00109111 | 0.00326124 |
| x^0 y^3 | -4.050150E-04 | 2.700820E-05 | 3.506790E-04 | 0.00315643 |
| x^4 y^0 | -4.283840E-05 | -4.537530E-05 | -1.149720E-04 | -1.862820E-04 |
| x^2 y^2 | 5.404910E-05 | -1.204170E-05 | 1.196100E-05 | 0.00124482 |
| x^0 y^4 | -1.727550E-05 | -1.939970E-06 | -2.363070E-05 | -3.857610E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -4.9497475 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -2.1213203 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 7.3) and (0, -7.3) | 1.8 | mm | 0.09 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (9.7, 0) | 2.4 | mm | 0.12 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The radius of surface 13 is printed "'37.758" and read as -37.758. The distance D9 is printed
  4.00, but the places are 1.00 mm apart. The places are used.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.016 to 0.029 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
