# Eyepiece for a reflecting head-worn display, with its lamp, 24 x 18 degrees

- lens: US6493146B2/numerical-example
- source: US6493146B2
- example: Numerical example, tables 1 and 2, in text.md
- type: headset eyepiece
- elements: 5
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 14.9
- wavelength_um: 0.58756
- reading: AI

## Description

A small reflecting display worn on the head, by Canon, with the lamp that lights it. From the eye
the light goes through a plastic prism with free curved faces, which works as the magnifier, then
through a polarizer and a flat lamp prism to the display. From there it goes back into the lamp
prism, is thrown to the side by total reflection and reaches the lamp. So the lamp light and the
picture use the same prism. The table runs backwards, from the eye to the lamp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives y, z and the turn about x of each surface from the middle of the eye. The
  places and tilts here were calculated from these numbers. A positive turn of the patent goes the
  other way than here.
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.058), (0, -9.058), (12, 0), (12, 9.058),
  (12, -9.058).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.70042 | air | stop, added plane, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -310.1617 | -1.8133727 | 1.571 / 33.8 | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -67.4317 | 6.4955672 | mirror | mirror inside the prism, surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -310.1617 | 5.2254762 | mirror | mirror inside the prism, total reflection, surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | infinity | 2.4489817 | air | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.1999988 | 1.49 / 40 | polarizer, surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.1999988 | air | surface 6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.8284226 | 1.517 / 41.8 | lamp prism, surface 7 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.6500033 | air | surface 8 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.6750073 | 1.574 / 55 | cover glass of the display, surface 9 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -0.6750073 | mirror | display, reflects, surface 10 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | -0.6500033 | air | surface 11 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | -0.7480467 | 1.517 / 41.8 | lamp prism, surface 12 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 3.0000043 | mirror | mirror inside the prism, total reflection, surface 13 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0.1999965 | 1.49 / 40 | polarizer, surface 14 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 2.3999988 | 1.697 / 36 | lens of the lamp, surface 15 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | -10 | 7.200007 | air | surface 16 in the patent |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 55.264 | 3.1045 | 55.264 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | 0.002034 | -0.0048316 | 0.002034 | 0.014178 |
| Z5 | -0.0017296 | -5.605300E-04 | -0.0017296 | -0.0030138 |
| Z9 | 2.237800E-05 | -4.733300E-05 | 2.237800E-05 | 4.029400E-04 |
| Z10 | -1.250600E-04 | -2.040800E-05 | -1.250600E-04 | -7.697500E-04 |
| Z11 | -3.983700E-07 | -2.221800E-06 | -3.983700E-07 | 5.991900E-05 |
| Z12 | -4.023300E-08 | -2.547800E-07 | -4.023300E-08 | -6.211400E-05 |
| Z13 | 1.230000E-07 | 5.507700E-07 | 1.230000E-07 | 2.918300E-05 |
| Z19 | -4.817100E-09 | -1.706800E-08 | -4.817100E-09 | -5.323100E-06 |
| Z20 | 5.017200E-09 | -8.600300E-09 | 5.017200E-09 | 6.474000E-06 |
| Z21 | -4.138900E-09 | 4.646400E-08 | -4.138900E-09 | -5.286900E-06 |
| Z22 | -3.022300E-10 | 5.716400E-10 | -3.022300E-10 | -1.493300E-07 |
| Z23 | -3.756100E-11 | 6.282900E-11 | -3.756100E-11 | 7.786100E-08 |
| Z24 | -1.299200E-11 | 3.477900E-11 | -1.299200E-11 | -1.559800E-07 |
| Z25 | 2.564200E-11 | 1.803200E-10 | 2.564200E-11 | 3.722300E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -22.41937 | 6.0579 | 0 | 0 | decenter first |
| 4 | 0 | 9.6669512 | 30.7073 | 0 | 0 | decenter first |
| 6 | 0 | -7.3855178 | -30.7073 | 0 | 0 | decenter first |
| 8 | 0 | 34.3352286 | -58.1061 | 0 | 0 | decenter first |
| 10 | 0 | -0.7734031 | 1.1434 | 0 | 0 | decenter first |
| 12 | 0 | 0.0000018 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0000018 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0000029 | 25.4476 | 0 | 0 | decenter first |
| 18 | 0 | 0.0000052 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -0.0000033 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0.0000033 | 0 | 0 | 0 | decenter first |
| 24 | 0 | -0.0000052 | 0 | 0 | 0 | decenter first |
| 26 | 0 | -0.3559638 | -25.4476 | 0 | 0 | decenter first |
| 28 | 0 | 13.3408262 | -42.7939 | 0 | 0 | decenter first |
| 30 | 0 | -0.0000017 | 0 | 0 | 0 | decenter first |
| 32 | 0 | -0.0000031 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta_y_1 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (0, 0) | 48.8 | deg | 0.12 | printed | Table 2 |
| theta_y_2 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (0, 9.058) | 47.4 | deg | 0.12 | printed | Table 2 |
| theta_y_3 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (0, -9.058) | 52.1 | deg | 0.12 | printed | Table 2 |
| theta_y_4 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (12, 0) | 48.8 | deg | 0.12 | printed | Table 2 |
| theta_x_4 | the same in the plane x, z | ray from the middle of the eye, field (12, 0) | 2.0 | deg | 0.05 | printed | Table 2 |
| theta_y_5 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (12, 9.058) | 47.7 | deg | 0.12 | printed | Table 2 |
| theta_x_5 | the same in the plane x, z | ray from the middle of the eye, field (12, 9.058) | 1.35 | deg | 0.05 | printed | Table 2 |
| theta_y_6 | angle of the ray at the lamp mirror (surface 13 of the patent), in the plane y, z of that surface, sign left out | ray from the middle of the eye, field (12, -9.058) | 51.9 | deg | 0.12 | printed | Table 2 |
| theta_x_6 | the same in the plane x, z | ray from the middle of the eye, field (12, -9.058) | 2.19 | deg | 0.05 | printed | Table 2 |

## Printed but not compared

- More fields of table 2: see text.md.

## Notes

- The display is surface 10 of the patent. A beam 4 mm wide meets there within 0.032 to 0.088 mm
  (rms diameter), from y = 2.58 to 8.99 mm and x = 0 to 4.09 mm. The last surface is the lamp,
  where the light does not form a picture.
- Misprints corrected: y of surface 9 is printed as "13 85089"; surface 11 is the same face and
  has 13.86089, which also gives the same cover glass thickness as z. The turn of the lamp
  (surface 17) is printed as 99.6987 degrees; all other faces of the lamp side have 93.6987.
- The abbreviations of the patent: TIR is total reflection, REFL a mirror.
- The patent designs for 525 nm but prints the indices of the d line. The angles come out right
  with these.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
