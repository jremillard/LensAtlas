# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 47 x 36.12 degrees

- lens: US6687057B1/embodiment-9
- source: US6687057B1
- example: Embodiment 9, table 9, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, freeform Zernike, toroid or cylinder, diffractive, mirror, tilted and decentered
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
the side face. The mirror carries a diffractive pattern of fine lines that corrects the color
errors of the plastic. The pattern itself is made of circles. The table runs backwards, from the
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
- Toroid: the curve in the YZ plane has the first radius. It is turned about a line parallel to y
  through the center of the second radius.
- Diffractive surface: it adds the light path in mm that its table gives, the sum of the numbers
  times x^m y^n, in the first order at 587.56 nm. At another wavelength λ the path is that times λ
  / 587.56 nm. The patent gives the terms c1, c2 and so on for x² + y² and its powers.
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
| 1 | sphere | infinity | 24.155 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -1776.45683 | 9.0136085 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | toroid | y: -65.44615, x: -55.81479 | -8.9626821 | mirror | mirror inside the prism, diffractive, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -1776.45683 | 10.7229998 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -25.47555 | 1.4300891 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8001028 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.3996055 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.8001028 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 |
|---|---|---|---|
| K | -278.27 | -278.27 | -7.4024 |
| r_norm | 1 | 1 | 1 |
| order | codev | codev | codev |
| Z4 | -0.0012085 | -0.0012085 | 0.0019749 |
| Z5 | -0.0013561 | -0.0013561 | 8.173700E-04 |
| Z9 | -7.534500E-06 | -7.534500E-06 | -2.220600E-04 |
| Z10 | -1.598100E-06 | -1.598100E-06 | 2.573700E-05 |
| Z11 | 7.507900E-07 | 7.507900E-07 | 1.537100E-05 |
| Z12 | -8.274100E-08 | -8.274100E-08 | 2.930900E-06 |
| Z13 | 5.333500E-08 | 5.333500E-08 | 7.079400E-06 |
| Z19 | -8.443500E-09 | -8.443500E-09 | -1.593000E-07 |
| Z20 | 1.351900E-09 | 1.351900E-09 | 3.054100E-07 |
| Z21 | -1.154900E-08 | -1.154900E-08 | -5.221100E-07 |
| Z22 | -4.021100E-10 | -4.021100E-10 | -2.374100E-08 |
| Z23 | -1.464800E-10 | -1.464800E-10 | -8.607300E-10 |
| Z24 | -6.301400E-11 | -6.301400E-11 | -1.259000E-08 |
| Z25 | 3.912700E-11 | 3.912700E-11 | -6.964400E-10 |

Diffractive terms of surface 5, in mm of light path at 0.58756 µm:

| term | surface 5 |
|---|---|
| x^2 y^0 | -2.715000E-04 |
| x^0 y^2 | -2.715000E-04 |
| x^4 y^0 | 4.273600E-08 |
| x^2 y^2 | 8.547200E-08 |
| x^0 y^4 | 4.273600E-08 |
| x^6 y^0 | -9.551600E-11 |
| x^4 y^2 | -2.865480E-10 |
| x^2 y^4 | -2.865480E-10 |
| x^0 y^6 | -9.551600E-11 |
| x^8 y^0 | -5.660800E-13 |
| x^6 y^2 | -2.264320E-12 |
| x^4 y^4 | -3.396480E-12 |
| x^2 y^6 | -2.264320E-12 |
| x^0 y^8 | -5.660800E-13 |
| x^10 y^0 | -6.554100E-16 |
| x^8 y^2 | -3.277050E-15 |
| x^6 y^4 | -6.554100E-15 |
| x^4 y^6 | -6.554100E-15 |
| x^2 y^8 | -3.277050E-15 |
| x^0 y^10 | -6.554100E-16 |
| x^12 y^0 | 9.663400E-19 |
| x^10 y^2 | 5.798040E-18 |
| x^8 y^4 | 1.449510E-17 |
| x^6 y^6 | 1.932680E-17 |
| x^4 y^8 | 1.449510E-17 |
| x^2 y^10 | 5.798040E-18 |
| x^0 y^12 | 9.663400E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.777 | -4.531 | 0 | 0 | decenter first |
| 4 | 0 | -2.1337297 | 27.941 | 0 | 0 | decenter first |
| 6 | 0 | -2.3384333 | -27.941 | 0 | 0 | decenter first |
| 8 | 0 | 23.6648583 | -53.416 | 0 | 0 | decenter first |
| 10 | 0 | -2.095488 | 7.878 | 0 | 0 | decenter first |
| 12 | 0 | 0.0007272 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0006616 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0007272 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 2.786 | mm | 0.005 | printed | Table 9, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 4.885 | mm | 0.005 | printed | Table 9, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 13.603 | mm | 0.005 | printed | Table 9, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 2.408 | mm | 0.005 | printed | Table 9, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- The table prints c13 twice for surface 2; the second one is c14, as for surface 4. c25 is
  printed as -6.3011e-11 for surface 2 and -6.3014e-11 for surface 4, the same face. The second is
  used.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.026 to 0.137 mm (rms diameter). The display is seen from y = -3.59 to 12.25 mm and x = 0 to
  10.23 mm.
- Order: the patent uses the order -1, so the terms have the opposite sign here. With the other
  sign the picture is not sharp.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
