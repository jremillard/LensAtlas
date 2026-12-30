# Folded camera lens with 15 freeform mirrors, 3.3 mm, 40 x 31 degrees

- lens: US6549332B2/embodiment-6
- source: US6549332B2
- example: embodiment 6
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens from blocks with fifteen curved mirrors inside. The mirrors are tilted and have no
axis of symmetry, only a plane. By Canon, from the patent "Reflecting optical system".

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
- Stop: surface 1, diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (15.3, 0), (15.3, 20), (15.3,
  -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | air | stop, surface 1 in the patent |
| 2 | sphere | -718.657 | 8 | 1.51633 / 64.15 | surface 2 in the patent |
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
| 14 | sphere | -8.427 | -2.27 | air | surface 8 in the patent |
| 15 | sphere | -4.043 | -15 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 9.7117083 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -9.326203 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 10.3382423 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -9.33 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 33.9325379 | mirror | mirror inside the prism, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | -12.755 | 2.75 | air | surface 15 in the patent |
| 28 | sphere | -12.533 | 7 | 1.51633 / 64.15 | surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -9.7117083 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 9.3353384 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | -10.3382423 | mirror | mirror inside the prism, surface 19 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 9.33 | mirror | mirror inside the prism, surface 20 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | infinity | -9.612617 | mirror | mirror inside the prism, surface 21 in the patent |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | -18.546 | -8.69 | air | surface 22 in the patent |
| 41 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 | surface 30 | surface 32 | surface 34 | surface 36 | surface 38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0399255 | -0.107533 | -0.0332535 | -0.0161346 | -0.0255168 | 0.0247466 | 0.0104628 | 0.0322622 | -6.231170E-04 | 0.0329901 | -0.0225191 | -0.01131 | -0.0321814 | -0.00694429 | -0.0308134 |
| x^0 y^2 | -0.0326768 | -0.022975 | -0.0190548 | -0.00399117 | -0.0230162 | 0.0217975 | -0.00104346 | 0.0257361 | 0.0183729 | 0.0278563 | -0.0211301 | -0.00684044 | -0.027505 | -0.0157952 | -0.0263297 |
| x^2 y^1 | -2.241960E-04 | -0.00557239 | -4.067750E-04 | -0.00145068 | -8.888100E-04 | 6.399960E-04 | 0.00162194 | -1.963480E-04 | -0.00891999 | -2.237950E-04 | 9.470050E-04 | -0.00257167 | 3.450610E-04 | -0.00593952 | 7.975960E-04 |
| x^0 y^3 | 2.305250E-05 | 0.00203115 | 7.441190E-04 | 6.911420E-04 | 2.328670E-04 | 9.974680E-05 | 0.00121962 | -5.945280E-05 | -0.00249773 | -1.990790E-04 | 7.858320E-05 | -0.0013654 | 3.570060E-06 | 0.00130589 | 2.349300E-04 |
| x^4 y^0 | -2.436830E-05 | -0.001122 | -6.282090E-05 | -1.261650E-04 | 1.010720E-05 | -2.177380E-05 | -2.133470E-05 | 3.167870E-05 | -0.00119674 | 3.282330E-05 | -2.282170E-05 | -3.740810E-05 | -2.773350E-05 | -1.190820E-04 | -2.975530E-05 |
| x^2 y^2 | -4.055030E-05 | -0.00142335 | -7.094930E-05 | -1.237440E-04 | -1.245500E-05 | -4.458790E-05 | 8.208260E-05 | 5.682320E-05 | -0.00142817 | 6.355800E-05 | -1.093380E-04 | 1.018700E-04 | -4.961410E-05 | 0.00111449 | -1.325320E-05 |
| x^0 y^4 | 1.289000E-07 | -2.273450E-04 | -4.588970E-06 | -1.157720E-04 | -6.409700E-05 | -4.727950E-05 | 9.879760E-05 | 2.823280E-05 | -4.472180E-04 | 3.240760E-05 | 7.746410E-07 | -1.898040E-04 | -2.730070E-05 | -2.591290E-04 | -3.559510E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -3.0016591 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -5.0864745 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.017495 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.1865472 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -2.723396 | -23 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 18 | 0 | -5.1652319 | -4 | 0 | 0 | decenter first |
| 20 | 0 | -5.8270866 | -12 | 0 | 0 | decenter first |
| 22 | 0 | -3.7627844 | -12 | 0 | 0 | decenter first |
| 24 | 0 | -5.83 | -16 | 0 | 0 | decenter first |
| 26 | 0 | -9.7299987 | 16 | 0 | 0 | decenter first |
| 29 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 31 | 0 | -5.1652319 | 4 | 0 | 0 | decenter first |
| 33 | 0 | -5.831154 | 12 | 0 | 0 | decenter first |
| 35 | 0 | -3.7627844 | 12 | 0 | 0 | decenter first |
| 37 | 0 | -5.83 | 16 | 0 | 0 | decenter first |
| 39 | 0 | -2.7563736 | -16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 20) and (0, -20) | 1.25 | mm | 0.062 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (15.3, 0) | 0.95 | mm | 0.048 | printed | head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray at y = 0.5, the edge of the stop | 3.30 | mm | 0.013 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.015 to 0.031 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
