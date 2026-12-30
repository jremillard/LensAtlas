# Folded camera lens with 5 freeform mirrors, 40 x 30.6 degrees

- lens: US6097550A/embodiment-5
- source: US6097550A
- example: embodiment 5
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by five
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. By Canon, from the patent "Optical system and image taking apparatus".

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
- Stop: surface 1, diameter 2.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (15.3, 0), (15.3, 20), (15.3,
  -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | air | stop, surface 1 in the patent |
| 2 | sphere | -4.794 | 8 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.2397913 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 7.8245177 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.3021457 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 7.8583282 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -6.4159188 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | -7.99 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0400388 | -0.0844999 | -0.0315053 | -0.0196174 | -0.0238344 |
| x^0 y^2 | -0.0322332 | -0.0177837 | -0.0180116 | -0.00698876 | -0.0217188 |
| x^2 y^1 | -3.254080E-04 | -0.00471937 | -0.00104045 | -0.00449553 | -0.00124235 |
| x^0 y^3 | -4.399870E-05 | 0.00143145 | 1.620480E-04 | -5.386370E-04 | -1.877550E-04 |
| x^4 y^0 | -6.251060E-05 | -8.665020E-04 | -6.574160E-05 | -3.061410E-04 | -2.893480E-05 |
| x^2 y^2 | -1.236490E-04 | -0.00301562 | -6.002740E-05 | -3.367670E-04 | 1.788030E-05 |
| x^0 y^4 | -4.263870E-05 | -4.585500E-04 | -8.469140E-05 | -1.944600E-04 | -2.826570E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -3.0016591 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -5.0864745 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.017495 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.1865472 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -2.723396 | -23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 20) and (0, -20) | 2 | mm | 0.1 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (15.3, 0) | 1.5 | mm | 0.075 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.015 to 0.069 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
