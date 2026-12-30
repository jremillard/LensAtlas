# Eyepiece for a head-worn display with a freeform prism, 50 x 38.55 degrees

- lens: US6384983B1/embodiment-2
- source: US6384983B1
- example: Embodiment 2, table 2, in text.md
- type: headset eyepiece
- elements: 3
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.275), (0, -19.275), (25, 0), (25, 19.275),
  (25, -19.275).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.632 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -587.1608 | 12.4339688 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22715 | -5.1044578 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -587.1608 | 11.4839861 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -21.46025 | 2.8223957 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8006154 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.3992316 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.8006154 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 196.82 | -1.2714e+13 | 196.82 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -0.003023 | -0.0014314 | -0.003023 | -0.0013332 |
| Z5 | 6.900700E-04 | -0.0037341 | 6.900700E-04 | 0.0075501 |
| Z9 | -1.265800E-05 | -7.061700E-06 | -1.265800E-05 | -1.051700E-04 |
| Z10 | -1.582800E-05 | -5.294600E-06 | -1.582800E-05 | -1.421500E-04 |
| Z11 | -4.133700E-08 | 6.809700E-08 | -4.133700E-08 | 8.629900E-06 |
| Z12 | 2.926800E-07 | -1.427500E-07 | 2.926800E-07 | -1.259500E-05 |
| Z13 | -1.494000E-07 | -3.778400E-08 | -1.494000E-07 | 9.891500E-06 |
| Z19 | 1.985900E-09 | -6.125600E-09 | 1.985900E-09 | -2.606000E-07 |
| Z20 | -3.589100E-09 | 4.270000E-09 | -3.589100E-09 | 2.979600E-07 |
| Z21 | 1.920700E-09 | -2.084400E-09 | 1.920700E-09 | -1.591200E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -12.226 | -10.084 | 0 | 0 | decenter first |
| 4 | 0 | 12.0673288 | 28.724 | 0 | 0 | decenter first |
| 6 | 0 | -16.5580348 | -28.724 | 0 | 0 | decenter first |
| 8 | 0 | 32.8832246 | -49.488 | 0 | 0 | decenter first |
| 10 | 0 | -2.7596846 | 11.889 | 0 | 0 | decenter first |
| 12 | 0 | -0.0000002 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0003036 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0000002 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 12.336 | mm | 0.005 | printed | Table 2, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | -1.452 | mm | 0.005 | printed | Table 2, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 23.982 | mm | 0.005 | printed | Table 2, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 0.525 | mm | 0.005 | printed | Table 2, hit points |
| y_top_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 19.275) | 20.093 | mm | 0.005 | printed | Table 2, hit points |
| y_top_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 19.275) | 10.133 | mm | 0.005 | printed | Table 2, hit points |
| y_top_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 19.275) | 36.889 | mm | 0.005 | printed | Table 2, hit points |
| y_top_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 19.275) | 9.351 | mm | 0.005 | printed | Table 2, hit points |
| y_bottom_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -19.275) | 3.883 | mm | 0.005 | printed | Table 2, hit points |
| y_bottom_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -19.275) | -12.06 | mm | 0.005 | printed | Table 2, hit points |
| y_bottom_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -19.275) | 9.399 | mm | 0.005 | printed | Table 2, hit points |
| y_bottom_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -19.275) | -7.925 | mm | 0.005 | printed | Table 2, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- The table prints the label c11 twice for surface 5. The second one stands where c14 belongs and
  is read as c14.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.025 to 0.113 mm (rms diameter). The display is seen from y = -5.58 to 11.19 mm and x = 0 to
  11.18 mm.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
