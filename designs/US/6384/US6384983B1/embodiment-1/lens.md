# Eyepiece for a head-worn display with a freeform prism, 50 x 38.55 degrees

- lens: US6384983B1/embodiment-1
- source: US6384983B1
- example: Embodiment 1, table 1, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 30.2
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display worn on the head, by Canon. One plastic prism with free curved
faces folds the light and works as the magnifier. The light goes through the front face, meets the
mirror, goes back to the front face, which throws it back by total reflection, and leaves through
the side face. A second lens with a free curved face stands in front of the display. The table
runs backwards, from the eye to the display.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.275), (0, -19.275), (25, 0), (25, 19.275),
  (25, -19.275).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.963 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -480.08713 | 11.7876949 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22713 | -4.9567937 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -480.08713 | 9.6670005 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -35.54844 | 3.9405178 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | Zernike | 38.936 | 1.7068723 | 1.571 / 33.8 | lens in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.4999848 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.7998505 | 1.492 / 57.4 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.399566 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.7998505 | 1.523 / 58.6 | plate in front of the display, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0 | air | surface 11 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 88.419 | -1.1377e+18 | 88.419 | 0 | 0 |
| r_norm | 1 | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev | codev |
| Z4 | -0.0025168 | -0.0016753 | -0.0025168 | -4.087900E-04 | -0.050169 |
| Z5 | 8.992800E-04 | -0.0036429 | 8.992800E-04 | -0.0017459 | 0.017147 |
| Z9 | -2.022700E-05 | -1.512600E-05 | -2.022700E-05 | 1.677600E-04 | 0.0025255 |
| Z10 | -2.736400E-05 | -4.897500E-06 | -2.736400E-05 | -6.652400E-05 | -0.0023624 |
| Z11 | 3.105700E-07 | -2.240600E-08 | 3.105700E-07 | 1.522100E-05 | 7.468600E-05 |
| Z12 | 4.836200E-08 | -1.172900E-07 | 4.836200E-08 | -1.857900E-05 | -4.080800E-05 |
| Z13 | -2.814000E-08 | 3.175200E-09 | -2.814000E-08 | 1.333300E-05 | 1.813900E-05 |
| Z19 | -9.430300E-11 | -3.991500E-09 | -9.430300E-11 | -2.128200E-07 | -7.279000E-08 |
| Z20 | 5.177900E-10 | 1.712700E-09 | 5.177900E-10 | -7.631000E-08 | -4.809900E-07 |
| Z21 | 1.044600E-09 | 4.950700E-10 | 1.044600E-09 | 1.805000E-07 | 6.042500E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -11.599 | -7.838 | 0 | 0 | decenter first |
| 4 | 0 | 10.9154575 | 29.229 | 0 | 0 | decenter first |
| 6 | 0 | -15.2815954 | -29.229 | 0 | 0 | decenter first |
| 8 | 0 | 34.2274518 | -49.533 | 0 | 0 | decenter first |
| 10 | 0 | 6.5196496 | 27.971 | 0 | 0 | decenter first |
| 12 | 0 | 0.0001033 | -16.538 | 0 | 0 | decenter first |
| 14 | 0 | -0.0004069 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0003412 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -0.0001771 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 0.0003412 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 11.655 | mm | 0.005 | printed | Table 1, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | -0.552 | mm | 0.005 | printed | Table 1, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 23.89 | mm | 0.005 | printed | Table 1, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | -1.871 | mm | 0.005 | printed | Table 1, hit points |
| y_center_6 | place y where the ray meets surface 6 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | -8.47 | mm | 0.005 | printed | Table 1, hit points |
| y_center_7 | place y where the ray meets surface 7 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | -8.328 | mm | 0.005 | printed | Table 1, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.014 to 0.113 mm (rms diameter). The display is seen from y = -16.59 to 0.17 mm and x = 0 to
  11.17 mm.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
