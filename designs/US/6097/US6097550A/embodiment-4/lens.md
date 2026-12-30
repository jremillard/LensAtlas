# Folded camera lens with 10 freeform mirrors, 48 x 37 degrees

- lens: US6097550A/embodiment-4
- source: US6097550A
- example: embodiment 4
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 29.1
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by ten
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
- Stop: surface 1, diameter 1.8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 24), (0, -24), (18.5, 0), (18.5, 24), (18.5,
  -24).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.38 | air | stop, surface 1 in the patent |
| 2 | sphere | 10 | 8.5 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.0284289 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.386452 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.9312811 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.3906492 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -6.9037864 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -16 | -2 | air | surface 8 in the patent |
| 15 | sphere | infinity | -7.5 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 9.064815 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -7.9901916 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 8.1575303 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -7.0862047 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 6.3441545 | mirror | mirror inside the prism, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 10.828 | 10.7 | air | surface 15 in the patent |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0392207 | -0.0832737 | -0.0306245 | -0.0204353 | -0.00804359 | 0.0380141 | -0.0436196 | 0.0274925 | 0.0168422 | 0.0210742 |
| x^0 y^2 | -0.0301088 | -0.0251157 | -0.0280333 | -0.0148552 | -0.00488571 | 0.0271153 | 0.0617509 | 0.0250508 | 0.0253809 | 0.0249102 |
| x^2 y^1 | -3.721500E-05 | -0.00622721 | -4.248910E-04 | -9.058080E-04 | -3.550830E-04 | -5.396230E-04 | 0.0140988 | 0.0011347 | 0.00350931 | 5.930600E-04 |
| x^0 y^3 | -8.777110E-04 | -4.598250E-04 | -3.722420E-05 | 0.00124936 | -1.108940E-04 | -1.163660E-04 | -0.00870369 | -3.896460E-04 | -8.632590E-04 | -5.868960E-05 |
| x^4 y^0 | 4.805630E-05 | 0.0011679 | -5.515780E-05 | -2.745510E-04 | -7.389510E-05 | -4.260120E-06 | 0.00491967 | 3.075710E-05 | 9.832730E-05 | 2.473580E-05 |
| x^2 y^2 | 1.833660E-04 | 4.367120E-04 | -5.922440E-05 | 2.591690E-06 | -2.054680E-05 | 7.237650E-05 | -0.00176474 | 4.780190E-05 | 9.447610E-05 | 2.130460E-05 |
| x^0 y^4 | 4.435350E-05 | -2.450700E-04 | -4.237100E-05 | 2.456790E-05 | -2.896390E-06 | 2.410340E-05 | 3.316650E-04 | 3.708000E-06 | 1.831360E-04 | 2.716190E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -2.9336448 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -5.4463771 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.2502797 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.4657144 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -2.9304835 | -23 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 25 | 0 | 0 | decenter first |
| 18 | 0 | -4.2248822 | -12 | 0 | 0 | decenter first |
| 20 | 0 | -6.0217388 | -12 | 0 | 0 | decenter first |
| 22 | 0 | -3.79821 | -13 | 0 | 0 | decenter first |
| 24 | 0 | -5.5377074 | -13 | 0 | 0 | decenter first |
| 26 | 0 | -2.9583278 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 24) and (0, -24) | 2 | mm | 0.1 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (18.5, 0) | 1.5 | mm | 0.075 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The radius of surface 8 is printed 16.000. With it the picture is blurred by 2.3 mm, with
  -16.000 only by 0.02 mm, so the minus sign is used.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.019 to 0.046 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
