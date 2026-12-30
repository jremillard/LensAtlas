# Folded camera lens with 5 freeform mirrors, 5.37 mm, 40 x 31 degrees

- lens: US6549332B2/embodiment-2
- source: US6549332B2
- example: embodiment 2
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.37
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens from blocks with five curved mirrors inside. The mirrors are tilted and have no axis
of symmetry, only a plane. By Canon, from the patent "Reflecting optical system".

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
| 2 | sphere | infinity | 8 | 1.51633 / 64.15 | surface 2 in the patent |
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
| 14 | sphere | -10.952 | -8.06 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0387628 | -0.0804832 | -0.0321031 | -0.0184016 | -0.0226946 |
| x^0 y^2 | -0.0307038 | -0.0146712 | -0.0154524 | -0.00351167 | -0.0208695 |
| x^2 y^1 | -2.476780E-04 | -0.00288424 | -6.309650E-04 | -0.00304934 | -0.00104282 |
| x^0 y^3 | 1.836600E-04 | 0.00182943 | 6.718830E-04 | 3.355680E-04 | 9.059910E-05 |
| x^4 y^0 | -9.912860E-06 | -7.746790E-04 | -5.654560E-05 | -1.934760E-04 | -3.076780E-05 |
| x^2 y^2 | -1.814790E-05 | -8.943160E-04 | -7.005250E-05 | -2.380330E-04 | -3.440330E-05 |
| x^0 y^4 | 1.820850E-05 | 7.710580E-05 | -4.484120E-05 | -1.524910E-04 | -4.516640E-05 |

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
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray at y = 1.2, the edge of the stop | 5.37 | mm | 0.022 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.011 to 0.035 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
