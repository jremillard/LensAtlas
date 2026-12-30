# Eyepiece of a laser scanning headset with a freeform prism, 36.7 mm, 50 x 28 degrees

- lens: US7145706B2/embodiment-2-eyepiece
- source: US7145706B2
- example: Numerical embodiment 2 (tables 3 and 4), in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 36.73
- half_field_deg: 27.9
- wavelength_um: 0.58756
- reading: AI

## Description

The patent is about a display without a screen: a laser beam, steered by a small swinging mirror,
paints the picture on a mirror surface behind the prism. The mirror surface spreads the light a
little. The same prism is used twice, for painting and for looking. This is the part that the eye
looks through. By Canon, from the patent "Image displaying apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as x, y, z and an angle about x, all from the middle
  of the pupil of the eye. The angle turns counterclockwise, from z towards +y. The shifts, tilts
  and distances here were calculated from these numbers.
- Zernike terms: the sum of the coefficients times Z_j(r, t) is added to the conic z = c r² / (1 +
  sqrt(1 - (1+K) c² r²)), with r in mm (r_norm = 1) and t the angle from the x axis. The order
  `codev` counts n = 0, 1, 2 and so on; within one n first cos(n t), cos((n-2) t) and so on down
  to m = 0 or 1, then sin with rising m. So Z4 = r² cos 2t, Z5 = 2r² - 1. The patent numbers them
  one higher: its c5 is Z4. Its c1 is K.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm). The patent prints a minus sign at the index
  after every mirror; it is left out here.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14), (0, -14), (25, 0), (25, 14), (25, -14).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.35997 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -290.141 | 5.0717154 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -70.2912 | -0.3790014 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -290.141 | 15.0060917 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -83.7271 | 2.4113935 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -2.412400E-04 | -1.478900E-04 | -2.412400E-04 | 4.519000E-04 |
| Z5 | -2.764300E-04 | 4.099500E-04 | -2.764300E-04 | -0.0011972 |
| Z9 | -2.781900E-06 | 2.997800E-07 | -2.781900E-06 | -9.168000E-08 |
| Z10 | -8.769000E-06 | -7.408500E-06 | -8.769000E-06 | -4.146300E-05 |
| Z11 | 2.600900E-08 | 3.577600E-08 | 2.600900E-08 | 9.556200E-07 |
| Z12 | -1.332200E-07 | -7.882400E-08 | -1.332200E-07 | -4.039800E-08 |
| Z13 | -8.456000E-08 | -2.318800E-08 | -8.456000E-08 | 3.267200E-07 |
| Z19 | -1.995500E-11 | 4.194000E-11 | -1.995500E-11 | -3.218900E-09 |
| Z20 | -1.886100E-11 | 1.423400E-10 | -1.886100E-11 | 2.036400E-09 |
| Z21 | 3.198800E-10 | -1.239500E-10 | 3.198800E-10 | 2.100400E-08 |
| Z22 | -4.390900E-12 | -2.550400E-12 | -4.390900E-12 | -7.195900E-10 |
| Z23 | 4.743900E-13 | -5.929500E-12 | 4.743900E-13 | 3.402900E-11 |
| Z24 | 9.656200E-15 | -2.696900E-12 | 9.656200E-15 | -8.890100E-11 |
| Z25 | -8.570000E-14 | 3.790100E-12 | -8.570000E-14 | -2.727600E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -29.4315 | -0.4896 | 0 | 0 | decenter first |
| 4 | 0 | 6.9994176 | 33.4137 | 0 | 0 | decenter first |
| 6 | 0 | -8.6354213 | -33.4137 | 0 | 0 | decenter first |
| 8 | 0 | 59.5473566 | -65.8749 | 0 | 0 | decenter first |
| 10 | 0 | 4.2085984 | 6.7284 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- This is the half between the eye and the painted picture (surfaces 1 to 6 of the table). The
  other half, from the picture to the swinging mirror and the laser, does not trace: the middle
  ray misses the last lenses. A misprint is likely, but was not found.
- Aperture: the text prints no pupil size for the eye. The rays for the check were traced with 4
  mm.
- Check: rays were traced to the last surface for all fields, with a pupil of 4 mm. They meet
  within 0.009 to 0.047 mm (rms diameter).
- Focal length: the patent prints none. 36.73 mm was traced with a ray close to the middle ray (in
  y it is 30.23 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
