# Folded camera lens with 10 freeform mirrors, 40 x 30.6 degrees

- lens: US6097550A/embodiment-3
- source: US6097550A
- example: embodiment 3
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
- Stop: surface 1, diameter 2.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (15.3, 0), (15.3, 20), (15.3,
  -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | sphere | 14.425 | 9 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.5110671 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.386452 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -9.399945 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.8347651 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -17.9498446 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 14.518 | -1.12 | air | surface 8 in the patent |
| 15 | sphere | 10.793 | -7.5 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 10.5958204 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -9.326203 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 10.3382423 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -9.33 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 9.612617 | mirror | mirror inside the prism, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 10.996 | 10.88 | air | surface 15 in the patent |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0396966 | -0.0566253 | -0.0342937 | -0.0132857 | -0.0177231 | 0.02356 | 0.011746 | 0.0317807 | 0.0195099 | 0.0310676 |
| x^0 y^2 | -0.0336307 | -0.0253395 | -0.0259606 | -0.00795044 | -0.0244124 | 0.0215931 | 0.00634969 | 0.0248115 | 0.00836494 | 0.0257651 |
| x^2 y^1 | -2.785240E-04 | -6.312250E-04 | -4.590740E-05 | 2.072400E-04 | -5.737490E-04 | -0.00116213 | 0.00294999 | -4.948980E-04 | 8.752010E-04 | -0.00116931 |
| x^0 y^3 | 1.738700E-04 | 0.00189082 | 3.099380E-04 | 0.00131549 | 3.877080E-04 | 7.790420E-05 | 4.355860E-04 | -1.445870E-05 | -0.00121953 | -1.394930E-04 |
| x^4 y^0 | 4.632540E-05 | -0.001844 | -1.817950E-05 | 3.753730E-05 | 2.033820E-05 | 5.571150E-05 | -1.953780E-04 | 3.132460E-05 | 7.444630E-05 | 1.849930E-05 |
| x^2 y^2 | 5.278110E-05 | 2.365010E-05 | -3.149420E-05 | -1.363620E-04 | -5.934480E-05 | 1.257830E-04 | -6.304400E-05 | 5.481060E-05 | -6.792980E-05 | 5.586850E-06 |
| x^0 y^4 | 9.153140E-05 | -5.583940E-04 | -3.611630E-05 | -1.508290E-04 | -5.597760E-05 | 1.691290E-05 | 2.487300E-05 | 2.977320E-05 | -1.245670E-04 | 8.980490E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -3.0922648 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -5.4463771 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.414152 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.6999388 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -7.619257 | -23 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 18 | 0 | -5.6351744 | -4 | 0 | 0 | decenter first |
| 20 | 0 | -5.8270866 | -12 | 0 | 0 | decenter first |
| 22 | 0 | -3.7627844 | -12 | 0 | 0 | decenter first |
| 24 | 0 | -5.83 | -16 | 0 | 0 | decenter first |
| 26 | 0 | -2.7563736 | 16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Aperture: the text leaves the diameter of the stop empty. The 2.4 mm of the embodiments 1 and 5,
  which have the same field, are used here.
- The size of the picture is not printed for this embodiment. The traced one is 4.0 x 3.0 mm, as
  printed for the embodiments 4 and 5.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.042 to 0.096 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
