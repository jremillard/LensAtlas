# Eyepiece of a laser scanning headset with a freeform prism, 53.0 mm, 50 x 28 degrees

- lens: US7145706B2/embodiment-3-eyepiece
- source: US7145706B2
- example: Numerical embodiment 3 (tables 5 and 6), in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 53.04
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
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.338 | air | stop, surface 1 in the patent |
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
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1 | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev | codev |
| Z4 | -0.0014922 | -7.634600E-04 | -0.0014922 | 9.512700E-05 | 0.0014424 |
| Z5 | -5.728100E-04 | -8.402600E-04 | -5.728100E-04 | 0.0037129 | 0.011131 |
| Z9 | -8.304700E-07 | 3.851800E-07 | -8.304700E-07 | -4.737600E-06 | 3.383600E-06 |
| Z10 | -5.083700E-06 | -4.007200E-07 | -5.083700E-06 | -2.129500E-06 | 2.044500E-05 |
| Z11 | 1.035000E-07 | 3.257800E-08 | 1.035000E-07 | -3.380500E-07 | 3.090400E-07 |
| Z12 | 6.372100E-09 | -3.080000E-08 | 6.372100E-09 | -1.542400E-08 | -2.944700E-07 |
| Z13 | -1.468800E-08 | -1.285300E-08 | -1.468800E-08 | 8.909500E-08 | -1.076200E-07 |
| Z19 | -7.354000E-11 | -9.394300E-11 | -7.354000E-11 | -9.485500E-10 | -2.435200E-09 |
| Z20 | -1.878000E-11 | -1.580700E-10 | -1.878000E-11 | -1.513400E-09 | 5.425800E-09 |
| Z21 | 7.632400E-10 | 9.026600E-11 | 7.632400E-10 | -6.704000E-09 | -2.907800E-08 |
| Z22 | -5.159300E-12 | -1.297400E-13 | -5.159300E-12 | -3.054600E-10 | -3.856500E-10 |
| Z23 | -4.698700E-13 | -2.347900E-12 | -4.698700E-13 | -6.369200E-14 | 3.878900E-11 |
| Z24 | 5.929700E-13 | -2.896300E-13 | 5.929700E-13 | -3.044900E-12 | -1.409800E-10 |
| Z25 | -5.832300E-13 | -1.503500E-12 | -5.832300E-13 | -2.799100E-11 | 8.711400E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15.42 | -0.75 | 0 | 0 | decenter first |
| 4 | 0 | -1.6025348 | 31.933 | 0 | 0 | decenter first |
| 6 | 0 | -2.4544147 | -31.933 | 0 | 0 | decenter first |
| 8 | 0 | 47.4872337 | -64.426 | 0 | 0 | decenter first |
| 10 | 0 | -11.9133217 | 21.189 | 0 | 0 | decenter first |
| 12 | 0 | 4.8174883 | -10.243 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal | focal length in x, traced, not printed | ray close to the middle ray | 53.04 | mm | 0.5 | calculated | this file |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- This is the half between the eye and the painted picture (surfaces 1 to 7 of the table). The
  whole path is in embodiment-3-whole.
- The ray straight ahead meets the picture 4.07 mm beside the zero point of the surface, as
  printed. The picture is sharp there. So "center" is not used as an expected value.
- Aperture: the text prints no pupil size for the eye. The rays for the check were traced with 4
  mm.
- Check: rays were traced to the last surface for all fields, with a pupil of 4 mm. They meet
  within 0.034 to 0.069 mm (rms diameter).
- Focal length: the patent prints none. 53.04 mm was traced with a ray close to the middle ray (in
  y it is 51.06 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
