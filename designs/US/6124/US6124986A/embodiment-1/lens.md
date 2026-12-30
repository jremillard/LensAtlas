# Folded zoom lens from two blocks with two freeform mirrors each, 2x

- lens: US6124986A/embodiment-1
- source: US6124986A
- example: first table with a zoom, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 5.89
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small camera with a sensor. The light goes through two blocks, each with two
curved mirrors inside and curved faces where the light goes in and out. The mirrors are tilted and
have no axis of symmetry, only a plane. The second block and the sensor move along one direction
to zoom. By Canon, from the patent "Zoom optical system and image pickup apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from surface 1. The angle turns counterclockwise, from z towards +y. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = the sum of C_mn x^m y^n, with C_02 for y²,
  C_20 for x², C_21 for x²y and so on. There is no base curve (radius infinity).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

| position | d8 | d15 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 7.84 | 5 | 2.0 | 23.4 | 14.5 | 19.1 |
| 2 | 1.55 | 8.41 | 3.0 | 16.1 | 9.8 | 13.0 |
| 3 | 1.01 | 8.97 | 4.0 | 12.2 | 7.4 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.74 | air | stop, surface 1 in the patent |
| 2 | sphere | -18.881 | 6 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.064815 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.1567701 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -7.631 | d8 | air | surface 5 in the patent |
| 9 | sphere | -26.761 | 8.5 | 1.51633 / 64.15 | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -9.064815 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 7.2504623 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 18.295 | d15 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.040167 | 0.00827377 | -0.0195361 | 2.841050E-04 |
| x^0 y^2 | -0.0191317 | 0.00365495 | -0.00761544 | 0.0174816 |
| x^2 y^1 | 9.918680E-04 | 0.00349503 | -6.318480E-05 | -6.226030E-04 |
| x^0 y^3 | 2.364590E-04 | 4.255370E-04 | 1.675230E-04 | 1.833720E-05 |
| x^4 y^0 | 3.028700E-05 | 2.179250E-04 | 4.721350E-06 | 7.180320E-05 |
| x^2 y^2 | -5.541650E-05 | 0.00112664 | 3.172650E-05 | 4.338590E-05 |
| x^0 y^4 | -7.779850E-06 | -9.140300E-05 | 3.653430E-05 | 1.465520E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.8035644 | 25 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 12 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.3809461 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the steps of surfaces 6 to 9 are printed as -3.41 and -3.97. These are the changes of
  the space D9 behind them. The spaces D5 = 7.83, 1.54, 1.00 give -6.29 and -6.83, and these also
  fit the printed steps of the image (-2.88 and -2.86). With them all three positions are sharp,
  with the printed ones the middle and the long position are blurred by 0.25 mm.
- The patent prints an image of 5.0 x 3.8 mm for these fields. The traced picture is sharp but
  smaller, about 3.6 to 4.7 x 2.6 to 3.3 mm, so the printed fields or the image size are probably
  those of another version.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.011 to 0.055 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 5.89 mm in x and 5.54 mm in y at the wide end, 9.98 and 11.00 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
