# See-through prism for a head-worn display

- lens: US6687057B1/embodiment-11
- source: US6687057B1
- example: Embodiment 11, table 11, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 19.6
- wavelength_um: 0.58756
- reading: AI

## Description

The view to the outside through the eyepiece of Embodiment 2, by Canon. A second prism is put on
the mirror face of the eyepiece. Together they work like a bent plate of glass, so the outside
looks as it is. The light runs forward here, from the outside to the eye.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.09), (0, -12.09), (15.9, 0), (15.9, 12.09),
  (15.9, -12.09).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | 289.66977 | 13.0566747 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | 73.42792 | 0.008118 | 1.571 / 33.8 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | 73.42792 | -3.2833168 | 1.571 / 33.8 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | 289.66977 | 29.0677907 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 27.346 | air | surface 6 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 27.56 | 1.8585 | 1.8585 | 27.56 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -4.807000E-04 | 0.0016847 | 0.0016847 | -4.807000E-04 |
| Z5 | 5.001900E-04 | 5.993400E-04 | 5.993500E-04 | 5.001900E-04 |
| Z9 | -3.183700E-06 | 8.508600E-06 | 8.508600E-06 | -3.183700E-06 |
| Z10 | 7.840700E-05 | -3.181500E-06 | -3.181500E-06 | 7.840700E-05 |
| Z11 | 1.068900E-06 | 2.516300E-07 | 2.516300E-07 | 1.068900E-06 |
| Z12 | 6.227200E-09 | 3.645200E-07 | 3.645200E-07 | 6.227200E-09 |
| Z13 | -1.879200E-08 | 1.274600E-07 | 1.274600E-07 | -1.879200E-08 |
| Z19 | 4.762100E-09 | -8.294400E-10 | -8.294400E-10 | 4.762100E-09 |
| Z20 | 1.106100E-08 | -9.604600E-10 | -9.604600E-10 | 1.106100E-08 |
| Z21 | 9.521900E-09 | -1.721300E-09 | -1.721300E-09 | 9.521900E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -22.603 | -5.574 | 0 | 0 | decenter first |
| 4 | 0 | 10.2432229 | -30.154 | 0 | 0 | decenter first |
| 6 | 0 | -0.0058394 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -11.758767 | 30.154 | 0 | 0 | decenter first |
| 10 | 0 | 19.8735792 | 5.574 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 22.414 | mm | 0.005 | printed | Table 11, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 12.776 | mm | 0.005 | printed | Table 11, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 12.776 | mm | 0.005 | printed | Table 11, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 22.615 | mm | 0.005 | printed | Table 11, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Misprint corrected: two signs of surface 4 (c11 and c21) differ from surface 3, which touches
  it. The mirror of the second embodiment, which is the same face, has the signs of surface 3.
- The light that reaches the eye on the axis starts 0.21 mm below the axis in front.
- The real pupil is the eye at the end, far behind surface 1. The file takes surface 1, which
  changes nothing for the expected values.
- The patent prints focal lengths of more than 2 m for this prism: it is nearly without power.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
