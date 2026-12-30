# Eyepiece for a head-worn display with a freeform prism, 47 x 36.12 degrees

- lens: US6384983B1/embodiment-6
- source: US6384983B1
- example: Embodiment 6, table 6, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 28.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.06), (0, -18.06), (23.5, 0), (23.5, 18.06),
  (23.5, -18.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.257 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -669.29946 | 9.7787314 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22716 | -8.2190655 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -669.29946 | 13.2232781 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -23.88523 | 2.2531037 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8001512 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.4001319 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.7993901 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 451.14 | -1.2714e+13 | 451.14 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -0.0026693 | -0.0013184 | -0.0026693 | -0.009155 |
| Z5 | -2.552900E-04 | -0.0037878 | -2.552900E-04 | 0.017094 |
| Z9 | -3.533200E-06 | -1.211400E-05 | -3.533200E-06 | -0.0012561 |
| Z10 | 6.323500E-06 | 1.182500E-05 | 6.323500E-06 | 6.568600E-04 |
| Z11 | 8.675800E-07 | 3.802500E-07 | 8.675800E-07 | 1.068500E-05 |
| Z12 | 1.491400E-07 | -3.642600E-07 | 1.491400E-07 | -2.353400E-05 |
| Z13 | -1.218500E-07 | 5.230200E-08 | -1.218500E-07 | 8.579000E-06 |
| Z19 | -8.966000E-09 | 1.205100E-09 | -8.966000E-09 | 4.408800E-07 |
| Z20 | 3.887800E-09 | -6.033700E-10 | 3.887800E-09 | 1.955900E-07 |
| Z21 | -1.592600E-08 | -8.326900E-09 | -1.592600E-08 | -9.634400E-08 |
| Z22 | -1.139700E-10 | -7.379100E-11 | -1.139700E-10 | -5.102500E-09 |
| Z23 | 1.723000E-11 | -4.049800E-11 | 1.723000E-11 | 3.242700E-09 |
| Z24 | -1.406900E-10 | 1.399500E-10 | -1.406900E-10 | 1.798000E-09 |
| Z25 | 7.480200E-11 | -6.042600E-11 | 7.480200E-11 | -4.269900E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.602 | -9.954 | 0 | 0 | decenter first |
| 4 | 0 | 0.7377792 | 28.743 | 0 | 0 | decenter first |
| 6 | 0 | -5.3492866 | -28.743 | 0 | 0 | decenter first |
| 8 | 0 | 21.5161434 | -52.485 | 0 | 0 | decenter first |
| 10 | 0 | -1.5008203 | 12.874 | 0 | 0 | decenter first |
| 12 | 0 | -0.0000446 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0006826 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0006932 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 3.654 | mm | 0.005 | printed | Table 6, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 1.925 | mm | 0.005 | printed | Table 6, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 14.182 | mm | 0.005 | printed | Table 6, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 4.56 | mm | 0.005 | printed | Table 6, hit points |
| y_top_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 11.387 | mm | 0.005 | printed | Table 6, hit points |
| y_top_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 12.974 | mm | 0.005 | printed | Table 6, hit points |
| y_top_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 26.448 | mm | 0.005 | printed | Table 6, hit points |
| y_top_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 13.188 | mm | 0.005 | printed | Table 6, hit points |
| y_bottom_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -5.011 | mm | 0.005 | printed | Table 6, hit points |
| y_bottom_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -8.614 | mm | 0.005 | printed | Table 6, hit points |
| y_bottom_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -0.094 | mm | 0.005 | printed | Table 6, hit points |
| y_bottom_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -3.295 | mm | 0.005 | printed | Table 6, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.025 to 0.155 mm (rms diameter). The display is seen from y = -2.16 to 13.65 mm and x = 0 to
  10.21 mm.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
