# Folded camera lens with 10 freeform mirrors, 5.32 mm, 40 x 31 degrees

- lens: US6549332B2/embodiment-3
- source: US6549332B2
- example: embodiment 3
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.32
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens from blocks with ten curved mirrors inside. The mirrors are tilted and have no axis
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
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | air | stop, surface 1 in the patent |
| 2 | sphere | -552.94 | 8 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.2397913 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 7.8245177 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.3021457 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 7.8583282 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -17.9498446 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 9.454 | -2.78 | air | surface 8 in the patent |
| 15 | sphere | 12.087 | -7 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 9.7117083 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -9.326203 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 10.3284608 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -9.32 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 9.612617 | mirror | mirror inside the prism, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 10.967 | 10.99 | air | surface 15 in the patent |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0411546 | -0.0814436 | -0.0359879 | -0.0112822 | -0.0170323 | 0.0233512 | 0.01173 | 0.0319858 | 0.0147716 | 0.0308719 |
| x^0 y^2 | -0.0330513 | -0.0265687 | -0.0253347 | -0.00770463 | -0.0253531 | 0.0213066 | 0.00573294 | 0.0250561 | 0.00772528 | 0.02574 |
| x^2 y^1 | -3.459490E-04 | 0.00137463 | 1.585910E-04 | 0.00102846 | -6.360300E-04 | -0.00116964 | 0.00115995 | -8.652360E-04 | 0.00249407 | -9.451230E-04 |
| x^0 y^3 | 1.353860E-04 | 0.00230675 | 4.695660E-04 | 0.00142491 | 3.506550E-04 | 7.473530E-05 | 5.383130E-04 | 8.176160E-05 | -0.00130043 | -1.577110E-04 |
| x^4 y^0 | -2.772440E-05 | -7.818620E-05 | -4.161830E-05 | -7.384090E-05 | -1.626590E-05 | 2.530720E-05 | -1.017600E-04 | 2.689290E-05 | -1.918140E-04 | 2.353760E-05 |
| x^2 y^2 | -6.710790E-05 | 5.829490E-04 | -7.238960E-05 | -3.277370E-04 | -9.996280E-05 | 1.192090E-04 | -2.772570E-04 | 2.518540E-05 | -6.382850E-04 | -3.124220E-05 |
| x^0 y^4 | 6.332810E-06 | -1.148630E-05 | -3.664620E-05 | -2.651840E-04 | -7.118540E-05 | 1.765550E-05 | 8.766780E-05 | 1.765800E-05 | 1.379070E-04 | 2.386270E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -3.0016591 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -5.0864745 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.017495 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.1865472 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -7.619257 | -23 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 18 | 0 | -5.1652319 | -4 | 0 | 0 | decenter first |
| 20 | 0 | -5.8270866 | -12 | 0 | 0 | decenter first |
| 22 | 0 | -3.7648636 | -12 | 0 | 0 | decenter first |
| 24 | 0 | -5.83 | -16 | 0 | 0 | decenter first |
| 26 | 0 | -2.7563736 | 16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 20) and (0, -20) | 2 | mm | 0.1 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (15.3, 0) | 1.5 | mm | 0.075 | printed | head of the table |

## Printed but not compared

- Reduced focal length 5.32 mm. The ray at the edge of the stop (y = 1.2) gives 5.26 mm.
- Curves of the lateral aberrations in figures of the patent.

## Notes

- The C03 of surface 13 is printed "-130043e-03" and read as -1.30043e-03. At one edge of the
  field the rays only meet within 0.12 mm. Another sign of C04 or of C03 at surface 12 would make
  it sharper. Nothing proves one of them, so the printed signs are kept.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.021 to 0.123 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
