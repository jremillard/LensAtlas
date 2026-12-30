# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 47 x 36.12 degrees

- lens: US6687057B1/embodiment-7
- source: US6687057B1
- example: Embodiment 7, table 7, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, freeform Zernike, diffractive, mirror, tilted and decentered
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
the side face. A plastic lens stands between the eye and the prism, and its flat back carries a
diffractive pattern of fine lines that corrects the color errors of the plastic. It has no axis of
symmetry. The table runs backwards, from the eye to the display.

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
- Diffractive surface: it adds the light path in mm that its table gives, the sum of the numbers
  times x^m y^n, in the first order at 587.56 nm. At another wavelength λ the path is that times λ
  / 587.56 nm. The patent gives the terms c3, c5 and so on for x², y², x² y, y³, x⁴, x² y², y⁴, x⁴
  y, x² y³, y⁵.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.06), (0, -18.06), (23.5, 0), (23.5, 18.06),
  (23.5, -18.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.014 | air | stop, surface 1 in the patent |
| 2 | sphere | 41.91813 | 5.464 | 1.492 / 57.4 | lens, surface 2 in the patent |
| 3 | sphere | infinity | 0.84 | air | diffractive, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -659.49349 | 10.6825892 | 1.571 / 33.8 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -0.22716 | -5.6476835 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -659.49349 | 14.5414305 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | Zernike | -25.84916 | 1.4927209 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.7999781 | 1.492 / 57.4 | plate in front of the display, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.399606 | air | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.7999781 | 1.523 / 58.6 | plate in front of the display, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0 | air | surface 11 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 344.11 | -1.2714e+13 | 344.11 | -0.99235 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -7.240300E-04 | -9.961700E-04 | -7.240300E-04 | -0.014259 |
| Z5 | 2.077500E-05 | -0.0025856 | 2.077500E-05 | 0.015695 |
| Z9 | 1.363600E-05 | -4.245000E-06 | 1.363600E-05 | -0.0011712 |
| Z10 | 9.984200E-06 | -1.136000E-05 | 9.984200E-06 | -3.073100E-04 |
| Z11 | 1.275100E-06 | 8.525400E-08 | 1.275100E-06 | -2.195500E-05 |
| Z12 | -1.071600E-08 | 5.724800E-08 | -1.071600E-08 | -6.510200E-06 |
| Z13 | -1.445900E-07 | 1.519500E-07 | -1.445900E-07 | 1.343200E-05 |
| Z19 | -4.309600E-09 | -6.625200E-09 | -4.309600E-09 | 1.931500E-07 |
| Z20 | 1.728700E-09 | 5.276200E-09 | 1.728700E-09 | -3.801300E-07 |
| Z21 | -9.876400E-09 | -6.936600E-09 | -9.876400E-09 | 5.995900E-07 |
| Z22 | -5.742500E-11 | -5.700800E-11 | -5.742500E-11 | 1.072100E-08 |
| Z23 | -3.643700E-11 | -1.038400E-10 | -3.643700E-11 | -5.355200E-09 |
| Z24 | -4.990600E-11 | 1.259500E-10 | -4.990600E-11 | 9.464230E-09 |
| Z25 | 2.680100E-11 | -1.385700E-10 | 2.680100E-11 | -2.087000E-09 |

Diffractive terms of surface 3, in mm of light path at 0.58756 µm:

| term | surface 3 |
|---|---|
| x^2 y^0 | -0.0010825 |
| x^0 y^2 | -8.959700E-04 |
| x^2 y^1 | -1.483100E-05 |
| x^0 y^3 | -4.549900E-05 |
| x^4 y^0 | 6.791400E-07 |
| x^2 y^2 | 1.408300E-06 |
| x^0 y^4 | 4.781400E-07 |
| x^4 y^1 | 2.970500E-08 |
| x^2 y^3 | 6.519100E-08 |
| x^0 y^5 | 2.055900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -9.711 | 0.469 | 0 | 0 | decenter first |
| 6 | 0 | 10.2337852 | 23.786 | 0 | 0 | decenter first |
| 8 | 0 | -13.6730298 | -23.786 | 0 | 0 | decenter first |
| 10 | 0 | 24.80686 | -50.41 | 0 | 0 | decenter first |
| 12 | 0 | 0.6829 | 9.941 | 0 | 0 | decenter first |
| 14 | 0 | -0.000282 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0001804 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -0.000282 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 9.712 | mm | 0.005 | printed | Table 7, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | -0.543 | mm | 0.005 | printed | Table 7, hit points |
| y_center_6 | place y where the ray meets surface 6 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 21.24 | mm | 0.005 | printed | Table 7, hit points |
| y_center_7 | place y where the ray meets surface 7 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 7.871 | mm | 0.005 | printed | Table 7, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Misprint corrected: c3 of the diffractive surface 3 is printed as 1.0825e-01. With it no picture
  forms. With 1.0825e-03 all fields are sharp to 0.05 mm, and so this is used. It also fits the
  next term, c5 = 8.9597e-04.
- c25 of surface 7 is printed as "9.46423-09" and read as 9.46423e-09.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.034 to 0.052 mm (rms diameter). The display is seen from y = -0.74 to 15.10 mm and x = 0 to
  10.36 mm.
- Surface 5 has a radius of about 0.227 mm with a huge conic constant. Together both give a plane:
  the shape is made by the free-form terms alone.
- Order: the patent uses the order -1, so the terms have the opposite sign here. With the other
  sign the picture is not sharp.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
