# Eyepiece for a head-worn display with a freeform prism, 47 x 36.12 degrees

- lens: US6384983B1/embodiment-4
- source: US6384983B1
- example: Embodiment 4, table 4, in text.md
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
| 1 | sphere | infinity | 24.84 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -662.03558 | 10.0674006 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22716 | -7.9929678 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -662.03558 | 14.1477083 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -28.59571 | 1.8339077 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8000781 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.399696 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.8000781 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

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
| Z25 | 4.540800E-11 | -3.043300E-11 | 4.540800E-11 | -3.336700E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.558 | -6.359 | 0 | 0 | decenter first |
| 4 | 0 | 2.0807591 | 27.289 | 0 | 0 | decenter first |
| 6 | 0 | -6.4648728 | -27.289 | 0 | 0 | decenter first |
| 8 | 0 | 21.846443 | -55.816 | 0 | 0 | decenter first |
| 10 | 0 | -0.8288116 | 15.496 | 0 | 0 | decenter first |
| 12 | 0 | -0.0001077 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0003099 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0001077 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 4.584 | mm | 0.005 | printed | Table 4, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 1.911 | mm | 0.005 | printed | Table 4, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 15.641 | mm | 0.005 | printed | Table 4, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 0) | 6.268 | mm | 0.005 | printed | Table 4, hit points |
| y_top_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 12.305 | mm | 0.005 | printed | Table 4, hit points |
| y_top_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 13.073 | mm | 0.005 | printed | Table 4, hit points |
| y_top_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 27.733 | mm | 0.005 | printed | Table 4, hit points |
| y_top_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, 18.06) | 14.765 | mm | 0.005 | printed | Table 4, hit points |
| y_bottom_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -3.705 | mm | 0.005 | printed | Table 4, hit points |
| y_bottom_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -8.489 | mm | 0.005 | printed | Table 4, hit points |
| y_bottom_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | 1.895 | mm | 0.005 | printed | Table 4, hit points |
| y_bottom_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, field (0, -18.06) | -1.696 | mm | 0.005 | printed | Table 4, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- The table prints the label c22 for the second free term c11 of surface 5 and uses c22 again
  later. The first one stands where c11 belongs and is read as c11.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.025 to 0.101 mm (rms diameter). The display is seen from y = -1.17 to 14.67 mm and x = 0 to
  10.15 mm.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
