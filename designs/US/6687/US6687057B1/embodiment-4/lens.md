# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 47 x 36.12 degrees

- lens: US6687057B1/embodiment-4
- source: US6687057B1
- example: Embodiment 4, table 4, in text.md
- type: headset eyepiece
- elements: 3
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.06), (0, -18.06), (23.5, 0), (23.5, 18.06),
  (23.5, -18.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.61 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -618.77538 | 11.0046996 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22715 | -8.3331682 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -618.77538 | 11.4062772 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -65.00757 | 2.3996637 | air | diffractive, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8002629 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.3997912 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.7995824 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 356.8 | -1.2714e+13 | 356.8 |
| r_norm | 1 | 1 | 1 |
| order | codev | codev | codev |
| Z4 | -0.0020567 | -0.0012149 | -0.0020567 |
| Z5 | -0.0010405 | -0.0039572 | -0.0010405 |
| Z9 | 8.399900E-06 | -3.580200E-06 | 8.399900E-06 |
| Z10 | 1.501300E-05 | 3.739300E-06 | 1.501300E-05 |
| Z11 | 1.084400E-06 | 1.472000E-07 | 1.084400E-06 |
| Z12 | -1.016600E-07 | -9.367400E-08 | -1.016600E-07 |
| Z13 | -3.762600E-08 | -7.626800E-08 | -3.762600E-08 |
| Z19 | -6.073700E-09 | 1.605200E-09 | -6.073700E-09 |
| Z20 | 3.903000E-09 | -6.162700E-10 | 3.903000E-09 |
| Z21 | -1.493600E-08 | -3.613900E-09 | -1.493600E-08 |
| Z22 | -1.335100E-10 | -6.659000E-11 | -1.335100E-10 |
| Z23 | 2.450700E-11 | -1.720900E-11 | 2.450700E-11 |
| Z24 | -5.564500E-11 | 8.686500E-11 | -5.564500E-11 |
| Z25 | 1.540000E-11 | -6.698300E-11 | 1.540000E-11 |

Diffractive terms of surface 9, in mm of light path at 0.58756 µm:

| term | surface 9 |
|---|---|
| x^2 y^0 | -0.001967 |
| x^0 y^2 | 0.001718 |
| x^2 y^1 | -5.017600E-05 |
| x^0 y^3 | -2.319700E-04 |
| x^4 y^0 | 4.860200E-17 |
| x^2 y^2 | 8.130200E-16 |
| x^0 y^4 | 2.874300E-17 |
| x^4 y^1 | -1.326000E-20 |
| x^2 y^3 | -1.259900E-20 |
| x^0 y^5 | -1.270900E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.132 | -1.337 | 0 | 0 | decenter first |
| 4 | 0 | 4.1873681 | 24.117 | 0 | 0 | decenter first |
| 6 | 0 | -8.3183996 | -24.117 | 0 | 0 | decenter first |
| 8 | 0 | 25.5078026 | -54.94 | 0 | 0 | decenter first |
| 10 | 0 | -1.5001944 | 13.396 | 0 | 0 | decenter first |
| 12 | 0 | 0.0005988 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.000067 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0001339 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 5.134 | mm | 0.005 | printed | Table 4, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 0.885 | mm | 0.005 | printed | Table 4, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 17.051 | mm | 0.005 | printed | Table 4, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 3.305 | mm | 0.005 | printed | Table 4, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.035 to 0.083 mm (rms diameter). The display is seen from y = -3.54 to 12.26 mm and x = 0 to
  10.17 mm.
- Surface 3 has a radius of about 0.227 mm with a huge conic constant. Together both give a plane:
  the shape is made by the free-form terms alone.
- Order: the patent uses the order -1, so the terms have the opposite sign here. With the other
  sign the picture is not sharp.
- The table also prints terms c21 to c27 of the diffractive face, all equal to c20. The formula of
  the patent ends at c20, so they are left out. They are too small to matter here.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
