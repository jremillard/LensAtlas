# Folded zoom lens with 14 freeform mirrors, 3.0x, 52.6 to 18.6 degrees

- lens: US6270224B1/embodiment-1
- source: US6270224B1
- example: embodiment 1
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens from three blocks with curved mirrors inside, five, four and five of them. The second
block, the stop and the third block move to zoom. The mirrors are tilted and have no axis of
symmetry, only a plane. By Canon, from the patent "Optical system and optical apparatus having the
same".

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
- Stop: surface 31, diameter 1.82.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 53, plane.

| position | d15 | d29 | d33 | d49 | stop diameter | half field y (deg) | half field x (deg) |
|---|---|---|---|---|---|---|---|
| 1 | -3 | -9.51 | -2 | 4.05 | 1.82 | 26.3 | 20.3 |
| 2 | -6.82 | -5.38 | -2.57 | 4.31 | 1.82 | 13.9 | 10.5 |
| 3 | -8.75 | -2.71 | -2 | 3 | 1.82 | 9.3 | 7 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are steps along Z between planes without tilt, worked out from the shifts that the patent prints. For the other positions use the fields (0, 13.9), (0, -13.9), (10.5, 0) and (0, 9.3), (0, -9.3), (7, 0).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -10 | 12.8 | 1.5725 / 57.76 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.5585127 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 5.9203984 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -7.2010474 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.2581228 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -4.2143852 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -15.561 | 0 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | plane without tilt, only for the zoom space |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 34.119 | -5.5000809 | 1.5725 / 57.76 | surface 8 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 5.6928658 | mirror | mirror inside the prism, surface 9 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | -5.6264074 | mirror | mirror inside the prism, surface 10 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 5.5884026 | mirror | mirror inside the prism, surface 11 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | -4.5692902 | mirror | mirror inside the prism, surface 12 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 8.858 | 0 | air | surface 13 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | d29 | air | plane without tilt, only for the zoom space |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | air | stop, surface 14 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | d33 | air | plane without tilt, only for the zoom space |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | 26.889 | -6.6001853 | 1.5725 / 57.76 | surface 15 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | XY polynomial | infinity | 7.7981871 | mirror | mirror inside the prism, surface 16 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | XY polynomial | infinity | -6.3952054 | mirror | mirror inside the prism, surface 17 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | XY polynomial | infinity | 7.7173478 | mirror | mirror inside the prism, surface 18 in the patent |
| 42 | coordinate break |  | 0 |  |  |
| 43 | XY polynomial | infinity | -6.0023243 | mirror | mirror inside the prism, surface 19 in the patent |
| 44 | coordinate break |  | 0 |  |  |
| 45 | XY polynomial | infinity | 4.2323603 | mirror | mirror inside the prism, surface 20 in the patent |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | 9.484 | 0 | air | surface 21 in the patent |
| 48 | coordinate break |  | 0 |  |  |
| 49 | sphere | infinity | d49 | air | plane without tilt, only for the zoom space |
| 50 | coordinate break |  | 0 |  |  |
| 51 | sphere | infinity | 4 | 1.51633 / 64.15 | surface 22 in the patent |
| 52 | sphere | infinity | 1 | air | surface 23 in the patent |
| 53 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 19 | surface 21 | surface 23 | surface 25 | surface 37 | surface 39 | surface 41 | surface 43 | surface 45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0420269 | -0.0902818 | -0.0436675 | -0.00818249 | -0.0211329 | 0.031215 | 8.479920E-04 | 0.0459632 | -0.08 | 0.0527232 | -0.0466337 | 0.0296401 | -0.00537233 | 0.00806324 |
| x^0 y^2 | -0.0212342 | -0.00761864 | -0.0243274 | -0.0184925 | -0.0265562 | 0.0243116 | -0.0250756 | 0.0404553 | -0.0290408 | 0.0187672 | 0.00563146 | 0.0234915 | -0.00263915 | 0.0284444 |
| x^2 y^1 | 9.171180E-05 | -0.00172415 | -5.931070E-04 | 0.00160755 | 2.820410E-04 | -0.00174279 | -0.00612416 | 0.00267661 | 0.0116013 | -0.0016419 | -0.00182539 | 0.00164372 | 0.00335104 | -9.983620E-04 |
| x^0 y^3 | 1.813740E-04 | 1.926140E-04 | 6.688450E-05 | -1.087920E-04 | 7.388080E-05 | 8.604490E-04 | 9.162890E-06 | -0.00185442 | -6.818820E-05 | 1.123730E-04 | 9.103930E-04 | -2.988880E-04 | -0.00199724 | -4.360350E-04 |
| x^4 y^0 | -6.481610E-05 | 0.0109034 | -1.395810E-04 | -4.140910E-04 | 2.486100E-05 | 7.875870E-05 | 2.464260E-04 | -6.350680E-05 | 8.311500E-04 | 2.115000E-04 | 4.320720E-04 | 7.771430E-06 | 6.502300E-05 | 1.407410E-04 |
| x^2 y^2 | -2.407290E-05 | -0.0012481 | -1.248910E-04 | -0.00121026 | -2.492660E-04 | -1.467710E-04 | -1.775370E-04 | 0.00123645 | -0.00243191 | 5.460610E-05 | -7.823800E-04 | 1.420340E-04 | 1.279010E-04 | 1.997100E-04 |
| x^0 y^4 | 1.852110E-05 | -2.709680E-04 | -6.164160E-05 | -1.795700E-04 | -3.463200E-05 | 6.032230E-05 | -6.542630E-05 | 4.881930E-04 | 3.360060E-04 | 1.890130E-05 | 3.211140E-05 | 1.338340E-04 | 2.064050E-04 | 8.307160E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -32.91 | 0 | 0 | decenter first |
| 4 | 0 | -4.8876462 | 15.96 | 0 | 0 | decenter first |
| 6 | 0 | -6.7805665 | 16.81 | 0 | 0 | decenter first |
| 8 | 0 | -4.512418 | 19.7 | 0 | 0 | decenter first |
| 10 | 0 | -6.6748067 | 15.97 | 0 | 0 | decenter first |
| 12 | 0 | -3.0462859 | -35.81 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 0.28 | 0 | 0 | decenter first |
| 16 | 0 | -0.01 | -0.28 | 0 | 0 | decenter first |
| 18 | 0 | -0.0031217 | -37.73 | 0 | 0 | decenter first |
| 20 | 0 | 4.4096007 | 0.76 | 0 | 0 | decenter first |
| 22 | 0 | 4.4794241 | 3.81 | 0 | 0 | decenter first |
| 24 | 0 | 3.8712732 | -0.8 | 0 | 0 | decenter first |
| 26 | 0 | 3.0615661 | 33.87 | 0 | 0 | decenter first |
| 28 | 0 | 0 | 0.37 | 0 | 0 | decenter first |
| 30 | 0 | -0.06 | -0.37 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 0.37 | 0 | 0 | decenter first |
| 34 | 0 | -0.01 | -0.37 | 0 | 0 | decenter first |
| 36 | 0 | -0.0073783 | 35.72 | 0 | 0 | decenter first |
| 38 | 0 | -5.6008105 | -14.55 | 0 | 0 | decenter first |
| 40 | 0 | -7.692324 | -14.57 | 0 | 0 | decenter first |
| 42 | 0 | -5.5452631 | -17.45 | 0 | 0 | decenter first |
| 44 | 0 | -8.005086 | -20.95 | 0 | 0 | decenter first |
| 46 | 0 | -2.6621657 | 32.21 | 0 | 0 | decenter first |
| 48 | 0 | 0 | -0.04 | 0 | 0 | decenter first |
| 50 | 0 | 0.01 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | position 1, fields (0, 26.3) and (0, -26.3) | 1.777 | mm | 0.089 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | position 1, field (20.3, 0) | 1.333 | mm | 0.067 | printed | head of the table |
| y2 | half of the picture along y, half the distance between the y of the two middle rays | position 2, fields (0, 13.9) and (0, -13.9) | 1.777 | mm | 0.089 | printed | head of the table |
| x2 | half of the picture along x, x of the middle ray | position 2, field (10.5, 0) | 1.333 | mm | 0.067 | printed | head of the table |
| y3 | half of the picture along y, half the distance between the y of the two middle rays | position 3, fields (0, 9.3) and (0, -9.3) | 1.777 | mm | 0.089 | printed | head of the table |
| x3 | half of the picture along x, x of the middle ray | position 3, field (7, 0) | 1.333 | mm | 0.067 | printed | head of the table |

## Printed but not compared

- F-number nearly 2.8, the same at all positions.
- Curves of the lateral aberrations in figures of the patent.

## Notes

- The angle of surface 20 is printed -32.17. The places of the surfaces and the law of reflection
  need +32.17, and this is used. At the lower edge of the field the rays only meet within about
  0.2 mm.
- The lower half of the field stays blurred at all positions and the focal length at the wide end is
  3.73 mm in x and 3.67 mm in y instead of 3.64 mm. So one more misprint of the table is likely; it was
  not found.
- Check: rays were traced through the stop to the image. In the three positions they meet within
  0.012 to 0.250, 0.014 to 0.344, 0.028 to 0.191 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
| f1 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 1, ray close to the axis, in x | 3.64 | mm | 0.18 | printed | text |
| f3 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 3, ray close to the axis, in x | 10.92 | mm | 0.55 | printed | text |
