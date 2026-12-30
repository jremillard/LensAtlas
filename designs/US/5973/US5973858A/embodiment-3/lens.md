# Camera lens with a converter 1.3x in y and 1.2x in x from two freeform mirrors

- lens: US5973858A/embodiment-3
- source: US5973858A
- example: numerical embodiment 3, converter with the master lens
- type: camera lens, folded
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 13.7
- wavelength_um: 0.58756
- reading: AI

## Description

A converter with two curved mirrors inside a solid block, in front of an ordinary camera lens with
four elements (the master lens of the patent). It stretches the picture: the power differs in the
two directions. The mirrors are tilted and have no axis of symmetry, only a plane. By Canon, from
the patent "Reflecting optical system and optical apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.9), (0, -7.9), (11.3, 0), (11.3, 7.9),
  (11.3, -7.9).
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
| 18 | sphere | infinity | 1.99 | air | surface 15 in the patent |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0126172 | -0.00205637 | -0.00269858 | 0.0126058 |
| x^0 y^2 | 0.0117064 | -0.00289686 | -0.00329595 | 0.0167177 |
| x^2 y^1 | -2.000660E-06 | 9.742110E-05 | 3.015760E-04 | 0.0011065 |
| x^0 y^3 | -9.147050E-04 | -4.285670E-05 | 2.309530E-04 | 0.00213411 |
| x^4 y^0 | -1.468410E-05 | -1.334630E-05 | -3.668530E-05 | -8.881680E-05 |
| x^2 y^2 | -9.445520E-06 | -1.130210E-05 | -5.257760E-05 | -1.602660E-04 |
| x^0 y^4 | -4.496140E-05 | 1.489770E-06 | -4.382240E-06 | -1.543450E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -4.9497475 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -2.1213203 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 7.9) and (0, -7.9) | 1.8 | mm | 0.09 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (11.3, 0) | 2.4 | mm | 0.12 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- For surface 2 two coefficients are printed without their names and signs. They are C02 =
  -2.89686e-03, which follows from the printed power of the mirror, and C03 = -4.28567e-05: with
  this sign the picture is sharp to 0.02 mm, with the other one to 0.14 mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.006 to 0.019 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
