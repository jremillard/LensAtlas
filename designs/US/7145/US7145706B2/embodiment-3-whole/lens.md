# Laser scanning headset, whole path from the eye to the laser, two freeform prisms

- lens: US7145706B2/embodiment-3-whole
- source: US7145706B2
- example: Numerical embodiment 3 (tables 5 and 6), in text.md
- type: laser scanner
- elements: 7
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

The patent is about a display without a screen: a laser beam, steered by a small swinging mirror,
paints the picture on a mirror surface behind the prism. The mirror surface spreads the light a
little. The same prism is used twice, for painting and for looking. This is the whole path, from
the eye over the painted picture and the second prism to the swinging mirror and the laser. By
Canon, from the patent "Image displaying apparatus".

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
- Stop: surface 32, diameter 1.4.
- Entrance pupil diameter 0.28.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.338 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -242.1649 | 7.2116413 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -101.5141 | -6.9679076 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -242.1649 | -0.1654255 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -41.1239 | 1.6588743 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | Zernike | -36.6052 | 5.9551601 | 1.5709 / 33.8 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -6.7169111 | mirror | mirror inside the prism, the painted picture, a mirror that spreads the light, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | Zernike | -36.6052 | -5.8527405 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -41.1239 | -42.7634283 | 1.5709 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | Zernike | -242.1649 | 7.2116413 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | Zernike | -101.5141 | 0 | 1.5709 / 33.8 | surface 11 in the patent |
| 22 | Zernike | -101.5141 | 9.5897398 | 1.5709 / 33.8 | surface 12 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | Zernike | -26.7032 | -12.1475091 | mirror | mirror inside the prism, surface 13 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | Zernike | -80.5852 | 8.6409844 | mirror | mirror inside the prism, surface 14 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | Zernike | -27.4085 | -10.2570438 | mirror | mirror inside the prism, surface 15 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | Zernike | -165.7329 | -14.526764 | air | surface 16 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | -14.6049812 | mirror | stop, the swinging mirror, here at rest, surface 17 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | -11.0395 | -2.0775015 | 1.5163 / 64.1 | surface 18 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | infinity | -0.3172766 | air | surface 19 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | sphere | -7.8395 | -2.7472124 | 1.5163 / 64.1 | surface 20 in the patent |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | 4.693 | -2.1216488 | 1.6477 / 33.8 | surface 21 in the patent |
| 41 | coordinate break |  | 0 |  |  |
| 42 | sphere | 16.4373 | -2.0001432 | air | surface 22 in the patent |
| 43 | coordinate break |  | 0 |  |  |
| 44 | sphere | infinity | -8.0000578 | 1.5168 / 64.2 | surface 23 in the patent |
| 45 | coordinate break |  | 0 |  |  |
| 46 | sphere | infinity | -0.5003938 | air | surface 24 in the patent |
| 47 | coordinate break |  | 0 |  |  |
| 48 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 15 | surface 17 | surface 19 | surface 21 | surface 22 | surface 24 | surface 26 | surface 28 | surface 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev | codev | codev | codev | codev | codev | codev | codev | codev | codev | codev |
| Z4 | -0.0014922 | -7.634600E-04 | -0.0014922 | 9.512700E-05 | 0.0014424 | 0.0014424 | 9.512700E-05 | -0.0014922 | -7.634600E-04 | -7.634600E-04 | 6.170000E-05 | 0.011727 | -0.0014676 | -0.0084119 |
| Z5 | -5.728100E-04 | -8.402600E-04 | -5.728100E-04 | 0.0037129 | 0.011131 | 0.011131 | 0.0037129 | -5.728100E-04 | -8.402600E-04 | -8.402600E-04 | -9.797700E-04 | 0.0074942 | -0.0021164 | -0.0049304 |
| Z9 | -8.304700E-07 | 3.851800E-07 | -8.304700E-07 | -4.737600E-06 | 3.383600E-06 | 3.383600E-06 | -4.737600E-06 | -8.304700E-07 | 3.851800E-07 | 3.851800E-07 | 7.429700E-06 | 6.014100E-04 | 3.186100E-05 | -0.0017558 |
| Z10 | -5.083700E-06 | -4.007200E-07 | -5.083700E-06 | -2.129500E-06 | 2.044500E-05 | 2.044500E-05 | -2.129500E-06 | -5.083700E-06 | -4.007200E-07 | -4.007200E-07 | -6.695400E-05 | 1.511700E-04 | -3.070000E-05 | -5.508600E-04 |
| Z11 | 1.035000E-07 | 3.257800E-08 | 1.035000E-07 | -3.380500E-07 | 3.090400E-07 | 3.090400E-07 | -3.380500E-07 | 1.035000E-07 | 3.257800E-08 | 3.257800E-08 | 4.266200E-06 | 5.536400E-05 | -8.345100E-06 | -1.395200E-04 |
| Z12 | 6.372100E-09 | -3.080000E-08 | 6.372100E-09 | -1.542400E-08 | -2.944700E-07 | -2.944700E-07 | -1.542400E-08 | 6.372100E-09 | -3.080000E-08 | -3.080000E-08 | 4.458400E-06 | 9.853700E-05 | -9.819100E-06 | -1.127300E-04 |
| Z13 | -1.468800E-08 | -1.285300E-08 | -1.468800E-08 | 8.909500E-08 | -1.076200E-07 | -1.076200E-07 | 8.909500E-08 | -1.468800E-08 | -1.285300E-08 | -1.285300E-08 | -7.944200E-07 | -1.824300E-04 | -3.211500E-06 | 7.047800E-06 |
| Z19 | -7.354000E-11 | -9.394300E-11 | -7.354000E-11 | -9.485500E-10 | -2.435200E-09 | -2.435200E-09 | -9.485500E-10 | -7.354000E-11 | -9.394300E-11 | -9.394300E-11 | -2.231100E-10 | 1.333000E-06 | -1.943200E-09 | -1.069300E-07 |
| Z20 | -1.878000E-11 | -1.580700E-10 | -1.878000E-11 | -1.513400E-09 | 5.425800E-09 | 5.425800E-09 | -1.513400E-09 | -1.878000E-11 | -1.580700E-10 | -1.580700E-10 | 2.591800E-08 | -1.171500E-06 | -9.849400E-09 | -5.375300E-07 |
| Z21 | 7.632400E-10 | 9.026600E-11 | 7.632400E-10 | -6.704000E-09 | -2.907800E-08 | -2.907800E-08 | -6.704000E-09 | 7.632400E-10 | 9.026600E-11 | 9.026600E-11 | 7.466200E-08 | 4.680700E-06 | 6.001400E-08 | -4.311200E-07 |
| Z22 | -5.159300E-12 | -1.297400E-13 | -5.159300E-12 | -3.054600E-10 | -3.856500E-10 | -3.856500E-10 | -3.054600E-10 | -5.159300E-12 | -1.297400E-13 | -1.297400E-13 | 3.963200E-10 | -7.428700E-07 | -4.641700E-09 | 1.061100E-07 |
| Z23 | -4.698700E-13 | -2.347900E-12 | -4.698700E-13 | -6.369200E-14 | 3.878900E-11 | 3.878900E-11 | -6.369200E-14 | -4.698700E-13 | -2.347900E-12 | -2.347900E-12 | -1.352900E-08 | -4.611300E-08 | -1.059700E-09 | 1.604000E-07 |
| Z24 | 5.929700E-13 | -2.896300E-13 | 5.929700E-13 | -3.044900E-12 | -1.409800E-10 | -1.409800E-10 | -3.044900E-12 | 5.929700E-13 | -2.896300E-13 | -2.896300E-13 | 2.638000E-09 | 6.268000E-07 | -1.222900E-09 | -1.269000E-08 |
| Z25 | -5.832300E-13 | -1.503500E-12 | -5.832300E-13 | -2.799100E-11 | 8.711400E-11 | 8.711400E-11 | -2.799100E-11 | -5.832300E-13 | -1.503500E-12 | -1.503500E-12 | 2.053700E-09 | -2.541400E-07 | -4.043700E-11 | -2.175000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15.42 | -0.75 | 0 | 0 | decenter first |
| 4 | 0 | -1.6025348 | 31.933 | 0 | 0 | decenter first |
| 6 | 0 | -2.4544147 | -31.933 | 0 | 0 | decenter first |
| 8 | 0 | 47.4872337 | -64.426 | 0 | 0 | decenter first |
| 10 | 0 | -11.9133217 | 21.189 | 0 | 0 | decenter first |
| 12 | 0 | 4.8174883 | -10.243 | 0 | 0 | decenter first |
| 14 | 0 | -3.6817429 | 10.243 | 0 | 0 | decenter first |
| 16 | 0 | 10.5083075 | -21.189 | 0 | 0 | decenter first |
| 18 | 0 | -20.6483397 | 64.426 | 0 | 0 | decenter first |
| 20 | 0 | -1.6025348 | 31.933 | 0 | 0 | decenter first |
| 23 | 0 | -8.1525934 | 48.605 | 0 | 0 | decenter first |
| 25 | 0 | 4.1453104 | 26.639 | 0 | 0 | decenter first |
| 27 | 0 | -5.2309072 | 43.905 | 0 | 0 | decenter first |
| 29 | 0 | 3.3144638 | 18.023 | 0 | 0 | decenter first |
| 31 | 0 | 1.1406652 | -168.57 | 0 | 0 | decenter first |
| 33 | 0 | 3.4968291 | 13.467 | 0 | 0 | decenter first |
| 35 | 0 | 0.0007862 | 0 | 0 | 0 | decenter first |
| 37 | 0 | -0.0007507 | 0 | 0 | 0 | decenter first |
| 39 | 0 | 0.0002512 | 0 | 0 | 0 | decenter first |
| 41 | 0 | 0.0006628 | 0 | 0 | 0 | decenter first |
| 43 | 0 | -0.0005153 | 0 | 0 | 0 | decenter first |
| 45 | 0 | 0.0001149 | 0 | 0 | 0 | decenter first |
| 47 | 0 | 0.0003006 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The swinging mirror is at rest here. It swings by 5.49 degrees to both sides and 4.118 degrees
  up and down; then the beam goes to another place of the picture, up to 25 and 14 degrees for the
  eye. So only the middle of the field is traced here.
- The table runs backwards, from the eye to the laser. A pupil of 0.28 mm at the eye fills the 1.4
  mm of the swinging mirror.
- Check: rays were traced to the last surface for all fields, with a pupil of 0.28 mm. They meet
  within 0.010 to 0.010 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
