# Eyepiece for a head-worn display with a freeform prism and a diffractive face, 47 x 36.12 degrees

- lens: US6687057B1/embodiment-6
- source: US6687057B1
- example: Embodiment 6, table 6, in text.md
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
the side face. A plate near the display carries a diffractive pattern of fine lines that corrects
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.06), (0, -18.06), (23.5, 0), (23.5, 18.06),
  (23.5, -18.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.438 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | -677.90873 | 10.4722402 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | -0.22716 | -6.9339868 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | Zernike | -677.90873 | 15.2274609 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | Zernike | -35.64215 | 1.6727893 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.7998506 | 1.492 / 57.4 | plate in front of the display, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.4002847 | air | diffractive, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.7998506 | 1.523 / 58.6 | plate in front of the display, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 383.33 | -1.2714e+13 | 383.33 | 0 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | -0.0018399 | -0.0014047 | -0.0018399 | -0.023384 |
| Z5 | 2.252300E-05 | -0.0035402 | 2.252300E-05 | 0.018957 |
| Z9 | 5.080400E-06 | -1.293900E-05 | 5.080400E-06 | -0.0014583 |
| Z10 | -7.707400E-06 | 2.331800E-06 | -7.707400E-06 | 3.603900E-04 |
| Z11 | 1.226200E-06 | 1.215200E-07 | 1.226200E-06 | -5.058800E-06 |
| Z12 | -3.588000E-09 | -2.124600E-07 | -3.588000E-09 | -1.745800E-05 |
| Z13 | -1.019200E-07 | 5.535300E-08 | -1.019200E-07 | 9.227900E-06 |
| Z19 | -7.681200E-09 | 2.197700E-09 | -7.681200E-09 | 3.346600E-07 |
| Z20 | 3.258400E-09 | -2.390400E-09 | 3.258400E-09 | 1.358900E-07 |
| Z21 | -2.298800E-08 | -3.086500E-09 | -2.298800E-08 | 3.788400E-07 |
| Z22 | -2.358800E-10 | -5.889900E-11 | -2.358800E-10 | 6.751600E-09 |
| Z23 | -1.429900E-11 | -6.129600E-11 | -1.429900E-11 | 6.585800E-10 |
| Z24 | -7.542400E-11 | 1.620800E-10 | -7.542400E-11 | 2.771200E-09 |
| Z25 | 4.338900E-11 | -9.470300E-11 | 4.338900E-11 | -4.160900E-09 |

Diffractive terms of surface 13, in mm of light path at 0.58756 µm:

| term | surface 13 |
|---|---|
| x^2 y^0 | -5.451900E-10 |
| x^0 y^2 | -2.194000E-09 |
| x^2 y^1 | 1.466200E-15 |
| x^0 y^3 | -3.106800E-15 |
| x^4 y^0 | -4.694900E-26 |
| x^2 y^2 | 2.564400E-22 |
| x^0 y^4 | -1.655500E-21 |
| x^4 y^1 | 1.035200E-33 |
| x^2 y^3 | -2.233600E-33 |
| x^0 y^5 | -1.612100E-33 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -7.021 | -7.093 | 0 | 0 | decenter first |
| 4 | 0 | 4.9084495 | 28.05 | 0 | 0 | decenter first |
| 6 | 0 | -9.2563772 | -28.05 | 0 | 0 | decenter first |
| 8 | 0 | 24.2623888 | -60.043 | 0 | 0 | decenter first |
| 10 | 0 | -1.1384981 | 23.089 | 0 | 0 | decenter first |
| 12 | 0 | -0.0001318 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0004135 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0001318 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 7.067 | mm | 0.005 | printed | Table 6, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 1.368 | mm | 0.005 | printed | Table 6, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 18.577 | mm | 0.005 | printed | Table 6, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 6.466 | mm | 0.005 | printed | Table 6, hit points |
| y_center_6 | place y where the ray meets surface 6 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 7.022 | mm | 0.005 | printed | Table 6, hit points |
| y_center_7 | place y where the ray meets surface 7 of the patent, in the axes of that surface | ray from the middle of the eye, straight ahead | 7.069 | mm | 0.005 | printed | Table 6, hit points |

## Printed but not compared

- Local radii and focal lengths along the middle ray: see text.md. They were used to check the
  numbers.

## Notes

- Misprint corrected: the distance behind surface 2 is printed as 9.876, the one back as -9.786.
  With 9.786 both ways all six printed hit points come out within 0.001 mm; with 9.876 they do
  not.
- Two labels are misprinted: the second c1 of surface 3 stands where c13 belongs, the second c25
  of surface 5 where c26 belongs.
- The diffractive terms of surface 7 are so small that they do nothing (1e-9 and less). Perhaps
  their unit was lost. They are kept as printed.
- Check: a beam 4 mm wide was traced from the eye to the display for all fields. It meets within
  0.028 to 0.111 mm (rms diameter). The display is seen from y = -0.80 to 15.02 mm and x = 0 to
  10.20 mm.
- Surface 3 has a radius of about 0.227 mm with a huge conic constant. Together both give a plane:
  the shape is made by the free-form terms alone.
- Order: the patent uses the order -1, so the terms have the opposite sign here.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
