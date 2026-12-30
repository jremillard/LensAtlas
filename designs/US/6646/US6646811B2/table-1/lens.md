# Eyepiece of a headset that also has a camera, freeform prism, 37.1 mm

- lens: US6646811B2/table-1
- source: US6646811B2
- example: Table 1, in text.md (the display part of all embodiments)
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 37.13
- wavelength_um: 0.58756
- reading: AI

## Description

A freeform prism in front of the eye and a small display behind a filter plate. In the patent a
camera looks through the same prism, so that the picture of the world is taken from the place of
the eye. This is the part that shows the display. By Canon, from the patent "Optical element and
compound display apparatus using the same".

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
- Field: not given.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.84 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -662.036 | 10.067437 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.227 | -7.9929678 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -662.036 | 14.1494157 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -28.596 | 4.2750174 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.2150339 | 1.6 / 50 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.5496626 | 1.45 / 50 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 329.61 | -1.2714e+13 | 329.61 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -0.0025107 | -0.0012936 | -0.0025107 | -0.013339 |
| Z5 | -4.557900E-04 | -0.0038853 | -4.557900E-04 | 0.017778 |
| Z9 | -4.483400E-06 | -7.698900E-06 | -4.483400E-06 | -0.0012618 |
| Z10 | 7.675100E-06 | 5.798800E-06 | 7.675100E-06 | 5.660500E-04 |
| Z11 | 6.105300E-07 | 2.816900E-07 | 6.105300E-07 | 1.984800E-06 |
| Z12 | -1.468100E-08 | -2.394800E-07 | -1.468100E-08 | -2.178700E-05 |
| Z13 | -9.405700E-08 | -3.480500E-08 | -9.405700E-08 | 6.932300E-06 |
| Z19 | -7.236200E-09 | 7.462000E-11 | -7.236200E-09 | 3.221200E-07 |
| Z20 | 7.998700E-10 | 6.934200E-10 | 7.998700E-10 | 1.988400E-07 |
| Z21 | -3.763100E-09 | -6.279900E-09 | -3.763100E-09 | 3.387400E-07 |
| Z22 | -4.787700E-11 | -3.972200E-11 | -4.787700E-11 | 4.425800E-09 |
| Z23 | -1.683300E-11 | -3.542900E-12 | -1.683300E-11 | 1.742900E-09 |
| Z24 | -7.937500E-11 | 7.357200E-11 | -7.937500E-11 | 8.095700E-10 |
| Z25 | 4.540800E-11 | -3.043300E-11 | 4.540600E-11 | -3.336700E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.558 | -6.36 | 0 | 0 | decenter first |
| 4 | 0 | 2.0805834 | 27.29 | 0 | 0 | decenter first |
| 6 | 0 | -6.4648728 | -27.29 | 0 | 0 | decenter first |
| 8 | 0 | 21.8490669 | -55.82 | 0 | 0 | decenter first |
| 10 | 0 | 5.4941557 | 15.5 | 0 | 0 | decenter first |
| 12 | 0 | -0.0006476 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0001489 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.024 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Aperture and field: the text prints none for this part. The rays for the check went to 12
  degrees in x and 9 degrees in y.
- Face 3 has a radius of -0.227 mm and the conic constant -1.27e+13. Together they are nearly a
  plane; the shape comes from the other terms.
- Check: rays were traced to the last surface for all fields, with a pupil of 4 mm. They meet
  within 0.046 to 0.069 mm (rms diameter).
- Focal length: the patent prints none. 37.13 mm was traced with a ray close to the middle ray (in
  y it is 34.32 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
