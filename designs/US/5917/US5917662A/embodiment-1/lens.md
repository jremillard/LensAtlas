# Folded camera lens with 2 freeform mirrors in one block, 27 x 20 degrees

- lens: US5917662A/embodiment-1
- source: US5917662A
- example: first numerical embodiment
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 16.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by two
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. By Canon, from the patent "Phototaking optical system and optical
device".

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
- Stop: surface 1, diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.2), (0, -10.2), (13.5, 0), (13.5, 10.2),
  (13.5, -10.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 8.5 | 1.7725 / 49.6 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.064815 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 7.7036162 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 4.9 | air | surface 5 in the patent |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.00943647 | -0.00404256 | 0.00160582 | -0.0711448 |
| x^0 y^2 | 0.00234902 | 0.00243812 | 0.016311 | 0.0277661 |
| x^2 y^1 | 0.00187107 | 0.00146969 | 0.00149312 | 0.00504098 |
| x^0 y^3 | 4.622790E-04 | 3.204100E-04 | -6.591080E-06 | -0.00121962 |
| x^4 y^0 | 9.863350E-05 | 1.069090E-05 | -2.051080E-04 | 1.000000E-10 |
| x^2 y^2 | 2.856970E-04 | 1.203040E-04 | -2.244160E-06 | 1.000000E-10 |
| x^0 y^4 | -2.598130E-04 | -7.175720E-05 | -2.123710E-05 | 1.000000E-10 |
| x^4 y^1 |  | -2.663190E-05 | 2.788910E-06 |  |
| x^2 y^3 |  | -8.751990E-07 | -4.623090E-06 |  |
| x^0 y^5 |  | 1.175650E-06 | 3.641360E-07 |  |
| x^6 y^0 |  | 1.818670E-06 | 7.968300E-07 |  |
| x^4 y^2 |  | 6.539030E-06 | 4.326170E-06 |  |
| x^2 y^4 |  | 2.125350E-06 | 1.540180E-07 |  |
| x^0 y^6 |  | 2.252730E-06 | 5.367240E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.5922552 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 10.2) and (0, -10.2) | 1.8 | mm | 0.09 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (13.5, 0) | 2.4 | mm | 0.12 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Field: the patent prints a horizontal half angle of 10.2 degrees, which it measures in the plane
  of y and z, and a vertical one of 13.5 degrees, along x. The text says that the longer side of the
  picture (4.8 mm) lies along y, but by the traced rays the angle of 10.2 degrees gives half of
  3.6 mm and the one of 13.5 degrees half of 4.8 mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.014 to 0.061 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
