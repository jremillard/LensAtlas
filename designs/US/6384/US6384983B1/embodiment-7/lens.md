# Eyepiece for a head-worn display with a freeform prism, 56 x 43.48 degrees

- lens: US6384983B1/embodiment-7
- source: US6384983B1
- example: Embodiment 7, table 7, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 33.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display worn on the head, by Canon. One plastic prism with free curved
faces folds the light and works as the magnifier. The light goes through the front face, meets the
mirror, goes back to the front face, which throws it back by total reflection, and leaves through
the side face. The table runs backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a shift in y, a tilt and a distance along z for each surface, all in the axes
  of surface 1. The places and tilts here were calculated from these numbers. A positive tilt of
  the patent turns the z axis towards +y, so its sign is the other way here.
- Zernike terms: the sum of the coefficients times Z_j(r, t) is added to the conic z = c r² / (1 +
  sqrt(1 - (1+K) c² r²)), with r in mm (r_norm = 1) and t the angle from the x axis. The order
  `codev` counts n = 0, 1, 2 and so on; within one n first cos(n t), cos((n-2) t) and so on down
  to m = 0 or 1, then sin with rising m. So Z4 = r² cos 2t, Z5 = 2r² - 1. The patent numbers them
  one higher: its c5 is Z4. Its c1 is K.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.74), (0, -21.74), (28, 0), (28, 21.74),
  (28, -21.74).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.366 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -658.97901 | 10.6401176 | 1.747 / 49.83 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22716 | -7.0945902 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -658.97901 | 15.8911461 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -32.02861 | 2.3803426 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1.0000783 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.399892 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.2150581 | 1.6 / 50 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.5497352 | 1.45 / 50 | plate in front of the display, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0 | air | surface 10 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 330.72 | -1.2714e+13 | 330.72 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -0.0028162 | -0.0014373 | -0.0028162 | -0.015816 |
| Z5 | -7.925200E-04 | -0.0041046 | -7.925200E-04 | 0.017948 |
| Z9 | 4.246300E-07 | -7.425200E-06 | 4.246300E-07 | -0.0012828 |
| Z10 | 9.800700E-06 | 1.971700E-06 | 9.800700E-06 | 4.748200E-04 |
| Z11 | 5.705900E-07 | 2.449900E-07 | 5.705900E-07 | -1.115300E-06 |
| Z12 | 3.884600E-09 | -2.226900E-07 | 3.884600E-09 | -1.706000E-05 |
| Z13 | -1.278700E-07 | -1.082400E-07 | -1.278700E-07 | 8.083800E-06 |
| Z19 | -6.849000E-09 | -9.190000E-10 | -6.849000E-09 | 3.268100E-07 |
| Z20 | 9.497700E-10 | 2.095200E-09 | 9.497700E-10 | 1.988100E-07 |
| Z21 | -5.499800E-09 | -4.339700E-09 | -5.499800E-09 | 1.854700E-07 |
| Z22 | -1.530700E-10 | -4.984400E-11 | -1.530700E-10 | 8.687200E-10 |
| Z23 | -1.582600E-11 | -7.614100E-12 | -1.582600E-11 | 4.296500E-09 |
| Z24 | -8.103900E-11 | 3.595500E-11 | -8.103900E-11 | 3.425600E-10 |
| Z25 | 4.564300E-11 | -2.816800E-11 | 4.564300E-11 | -3.365300E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -6.467 | -2.752 | 0 | 0 | decenter first |
| 4 | 0 | 5.2662095 | 26.97 | 0 | 0 | decenter first |
| 6 | 0 | -9.519026 | -26.97 | 0 | 0 | decenter first |
| 8 | 0 | 24.8436704 | -60.688 | 0 | 0 | decenter first |
| 10 | 0 | 8.1560717 | 8.991 | 0 | 0 | decenter first |
| 12 | 0 | 0.0005813 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0006045 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.00005 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -0.0004534 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 6.474 | mm | 0.005 | printed | Table 7, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 0.99 | mm | 0.005 | printed | Table 7, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 19.761 | mm | 0.005 | printed | Table 7, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 9.785 | mm | 0.005 | printed | Table 7, hit points |
| y_top_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 21.74) | 15.123 | mm | 0.005 | printed | Table 7, hit points |
| y_top_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 21.74) | 13.763 | mm | 0.005 | printed | Table 7, hit points |
| y_top_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 21.74) | 32.806 | mm | 0.005 | printed | Table 7, hit points |
| y_top_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 21.74) | 17.804 | mm | 0.005 | printed | Table 7, hit points |
| y_bottom_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -21.74) | -2.505 | mm | 0.005 | printed | Table 7, hit points |
| y_bottom_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -21.74) | -10.508 | mm | 0.005 | printed | Table 7, hit points |
| y_bottom_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -21.74) | 3.772 | mm | 0.005 | printed | Table 7, hit points |
| y_bottom_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -21.74) | 0.884 | mm | 0.005 | printed | Table 7, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.008 to 0.178 mm (rms diameter). The display is seen from y = -7.49 to 9.55 mm and x = 0 to
  10.79 mm.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
