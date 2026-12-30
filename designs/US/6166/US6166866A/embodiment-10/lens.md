# Folded camera lens with 5 freeform mirrors in one block, 63.4 x 49.6 degrees

- lens: US6166866A/embodiment-10
- source: US6166866A
- example: embodiment 10
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 37.6
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by five
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. By Canon, from the patent "Reflecting type optical system".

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
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 31.7), (0, -31.7), (24.8, 0), (24.8, 31.7),
  (24.8, -31.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.51 | air | stop, surface 1 in the patent |
| 2 | sphere | 10 | 11 | 1.5831 / 30.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -8.9367592 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 7.6094561 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -9.2717777 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 9.5248383 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | off-axis conic | infinity | -8.8247938 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -22.319 | -6.12 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 |
|---|---|---|---|---|
| a | -16.2082 | -6.04401 | -18.8694 | 17.3176 |
| b | -14.9848 | 9.16117 | 27.0209 | -7.42208 |
| t (deg) | 25.5369 | -48.37 | -73.2613 | -2.00865 |
| x^2 y^1 | -2.572390E-04 | -0.00234078 | -0.0032861 | -0.00106651 |
| x^0 y^3 | 4.681790E-04 | 2.519810E-04 | 0.00141397 | 1.404610E-04 |
| x^4 y^0 | -6.208570E-05 | -0.00226683 | -5.893340E-05 | -4.213480E-05 |
| x^2 y^2 | 9.169890E-05 | -4.142660E-05 | 2.049310E-04 | -4.702930E-05 |
| x^0 y^4 | 1.152670E-04 | 2.219310E-04 | 1.243230E-04 | -4.751560E-05 |

| term | surface 10 |
|---|---|
| K | 0 |
| x^2 y^1 | -0.00375729 |
| x^0 y^3 | 1.843910E-04 |
| x^4 y^0 | -1.408840E-04 |
| x^2 y^2 | -9.897590E-05 |
| x^0 y^4 | -3.270250E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.163224 | 15.46 | 0 | 0 | decenter first |
| 7 | 0 | -6.4909304 | 18.46 | 0 | 0 | decenter first |
| 9 | 0 | -3.7429051 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -5.5062833 | 6.54 | 0 | 0 | decenter first |
| 13 | 0 | -3.8298061 | -23.46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 31.7) and (0, -31.7) | 2 | mm | 0.25 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (24.8, 0) | 1.5 | mm | 0.28 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The traced picture measures 3.61 mm along y and 3.42 mm along x, the printed size is 4 and 3 mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.033 to 0.078 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
