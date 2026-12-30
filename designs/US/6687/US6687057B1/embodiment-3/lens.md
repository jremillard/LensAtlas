# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 31.8 x 24.18 degrees

- lens: US6687057B1/embodiment-3
- source: US6687057B1
- example: Embodiment 3, table 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform Zernike, diffractive, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 19.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display worn on the head, by Canon. One plastic prism with free curved
faces folds the light and works as the magnifier. The light goes through the front face, meets the
mirror, goes back to the front face, which throws it back by total reflection, and leaves through
the side face. The mirror and the side face carry diffractive patterns of fine lines that corrects
the color errors of the plastic. It has no axis of symmetry. The table runs backwards, from the
eye to the display.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.09), (0, -12.09), (15.9, 0), (15.9, 12.09),
  (15.9, -12.09).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -203.61204 | 5.25809 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -47.57081 | -1.7562178 | mirror | mirror inside the prism, diffractive, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -203.61204 | 7.8066163 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 683.94222 | 5.7603704 | air | diffractive, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 |
|---|---|---|
| K | 11.924 | 11.924 |
| r_norm | 1 | 1 |
| order | codev | codev |
| Z4 | 5.490700E-04 | 5.490700E-04 |
| Z5 | -0.0011813 | -0.0011813 |
| Z9 | 7.218700E-07 | 7.218700E-07 |
| Z10 | -7.658200E-05 | -7.658200E-05 |
| Z11 | -1.186500E-06 | -1.186500E-06 |
| Z12 | 3.186300E-07 | 3.186300E-07 |
| Z13 | 2.113000E-07 | 2.113000E-07 |
| Z19 | -4.522800E-09 | -4.522800E-09 |
| Z20 | -2.575000E-09 | -2.575000E-09 |
| Z21 | 7.653900E-09 | 7.653900E-09 |

Diffractive terms of surface 5, in mm of light path at 0.58756 µm:

| term | surface 5 |
|---|---|
| x^2 y^0 | -2.992700E-04 |
| x^0 y^2 | 0.0017133 |
| x^2 y^1 | 1.978700E-05 |
| x^0 y^3 | 6.267000E-05 |
| x^4 y^0 | 1.248700E-06 |
| x^2 y^2 | 1.925400E-06 |
| x^0 y^4 | -7.246600E-07 |
| x^4 y^1 | -4.777800E-08 |
| x^2 y^3 | -2.158700E-07 |
| x^0 y^5 | -4.487800E-08 |

Diffractive terms of surface 9, in mm of light path at 0.58756 µm:

| term | surface 9 |
|---|---|
| x^2 y^0 | 0.0021435 |
| x^0 y^2 | -0.017343 |
| x^2 y^1 | -4.669800E-04 |
| x^0 y^3 | 7.117600E-04 |
| x^4 y^0 | -3.678600E-05 |
| x^2 y^2 | 5.500700E-05 |
| x^0 y^4 | -6.316500E-05 |
| x^4 y^1 | 8.126600E-07 |
| x^2 y^3 | -1.860000E-08 |
| x^0 y^5 | 2.282300E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -14.836 | 10.209 | 0 | 0 | decenter first |
| 4 | 0 | 7.4935804 | 23.996 | 0 | 0 | decenter first |
| 6 | 0 | -8.9842616 | -23.996 | 0 | 0 | decenter first |
| 8 | 0 | 31.4658132 | -74.099 | 0 | 0 | decenter first |
| 10 | 0 | 2.5436977 | 18.711 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 14.891 | mm | 0.005 | printed | Table 3, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 9.328 | mm | 0.005 | printed | Table 3, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 24.467 | mm | 0.005 | printed | Table 3, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 6.58 | mm | 0.005 | printed | Table 3, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Misprint corrected: two signs of surface 4 (c12 = +1.1865e-06 and c21 = +2.5750e-09) differ from
  surface 2, though it is the same face. With the signs of surface 2 the printed hit points come
  out within 0.001 mm and the picture is sharp, so they are used.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.042 to 0.079 mm (rms diameter). The display is seen from y = -4.14 to 7.13 mm and x = 0 to
  6.65 mm.
- Order: the patent uses the order -1, so the terms have the opposite sign here. With the other
  sign the picture is not sharp.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
