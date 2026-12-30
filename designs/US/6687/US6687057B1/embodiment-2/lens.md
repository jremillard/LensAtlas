# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 31.8 x 24.18 degrees

- lens: US6687057B1/embodiment-2
- source: US6687057B1
- example: Embodiment 2, table 2, in text.md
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
the side face. The side face carries a diffractive pattern of fine lines that corrects the color
errors of the plastic. It has no axis of symmetry. The table runs backwards, from the eye to the
display.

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
| 3 | Zernike | -289.66977 | 3.0677202 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -73.42792 | 3.2833168 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -289.66977 | 10.2999555 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -515.16724 | 5.5174398 | air | diffractive, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 27.56 | 1.8585 | 27.56 |
| r_norm | 1 | 1 | 1 |
| order | codev | codev | codev |
| Z4 | 4.807000E-04 | -0.0016847 | 4.807000E-04 |
| Z5 | -5.001900E-04 | -5.993500E-04 | -5.001900E-04 |
| Z9 | 3.183700E-06 | -8.508600E-06 | 3.183700E-06 |
| Z10 | -7.840700E-05 | 3.181500E-06 | -7.840700E-05 |
| Z11 | -1.068900E-06 | -2.516300E-07 | -1.068900E-06 |
| Z12 | -6.227200E-09 | -3.645200E-07 | -6.227200E-09 |
| Z13 | 1.879200E-08 | -1.274600E-07 | 1.879200E-08 |
| Z19 | -4.762100E-09 | 8.294400E-10 | -4.762100E-09 |
| Z20 | -1.106100E-08 | 9.604600E-10 | -1.106100E-08 |
| Z21 | -9.521900E-09 | 1.721300E-09 | -9.521900E-09 |

Diffractive terms of surface 9, in mm of light path at 0.58756 µm:

| term | surface 9 |
|---|---|
| x^2 y^0 | 0.002181 |
| x^0 y^2 | -0.0019762 |
| x^2 y^1 | -7.893800E-04 |
| x^0 y^3 | 6.097600E-04 |
| x^4 y^0 | -3.543000E-05 |
| x^2 y^2 | 9.306200E-05 |
| x^0 y^4 | -7.364900E-05 |
| x^4 y^1 | -1.583900E-06 |
| x^2 y^3 | -2.841300E-06 |
| x^0 y^5 | 2.383400E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -22.603 | 5.574 | 0 | 0 | decenter first |
| 4 | 0 | 11.8168466 | 30.154 | 0 | 0 | decenter first |
| 6 | 0 | -11.758767 | -30.154 | 0 | 0 | decenter first |
| 8 | 0 | 40.7772598 | -69.285 | 0 | 0 | decenter first |
| 10 | 0 | 1.599057 | 18.618 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 22.621 | mm | 0.005 | printed | Table 2, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 12.784 | mm | 0.005 | printed | Table 2, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 33.694 | mm | 0.005 | printed | Table 2, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 6.36 | mm | 0.005 | printed | Table 2, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.038 to 0.159 mm (rms diameter). The display is seen from y = -2.96 to 8.30 mm and x = 0 to
  6.87 mm.
- Order: the patent uses the order -1, so the terms have the opposite sign here. With the other
  sign the picture is not sharp.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
