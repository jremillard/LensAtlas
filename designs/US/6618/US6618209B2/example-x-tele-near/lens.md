# 2x zoom lens with a mirror that changes shape for focusing, telephoto end, near object, example X

- lens: US6618209B2/example-x-tele-near
- source: US6618209B2
- example: example X, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 8.94
- f_number: 4.05
- half_field_deg: 17.3
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for digital cameras by Olympus. The middle lens group moves for zooming. A thin mirror
behind the front lens turns the light by 90 degrees. It is flat for far objects, and a voltage
bends it to focus on near ones. This file has the lens at the telephoto end with the mirror for an
object at 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. At each mirror
  one coordinate break tilts the axes to the mirror, and the next one turns them on by the same
  angle and points z along the light again, so the light always runs towards +z between the
  mirrors.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the tilt of each
  mirror against this ray. The shifts and tilts here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 200 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 2.21.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.59), (0, -10.59), (13.99, 0), (13.99,
  10.59), (13.99, -10.59).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 476.829 | 0.8277 | 1.72916 / 54.68 | surface 1 in the patent |
| 2 | sphere | 10.7073 | 6.0011 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -2.6868502 | mirror | mirror that changes its shape, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 0.336 | air | stop, surface 4 in the patent |
| 7 | sphere | -40.5577 | 9.3684 | 1.84666 / 23.78 | surface 5 in the patent |
| 8 | even asphere | -11.246 | 0.1208 | air | surface 6 in the patent |
| 9 | sphere | 5.656 | 4.1371 | 1.744 / 44.78 | surface 7 in the patent |
| 10 | sphere | -4.8138 | 0.7991 | 1.84666 / 23.78 | surface 8 in the patent |
| 11 | sphere | 4.5743 | 0.8756 | air | surface 9 in the patent |
| 12 | sphere | 25.1834 | 0.799 | 1.48749 / 70.23 | surface 10 in the patent |
| 13 | sphere | 7.2677 | 8.7426 | air | surface 11 in the patent |
| 14 | sphere | 9.5169 | 3.9925 | 1.48749 / 70.23 | surface 12 in the patent |
| 15 | even asphere | -6.7051 | 0.1082 | air | surface 13 in the patent |
| 16 | sphere | infinity | 1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | infinity | 1 | 1.54771 / 62.84 | surface 15 in the patent |
| 18 | sphere | infinity | 0.8 | air | surface 16 in the patent |
| 19 | sphere | infinity | 0.7 | 1.51633 / 64.14 | surface 17 in the patent |
| 20 | sphere | infinity | 1.1481 | air | surface 18 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.639900E-05 | -1.288900E-06 | -2.997600E-07 | 0 |
| 15 | 0 | 0.0021356 | -8.154800E-05 | 5.264900E-06 | -1.437500E-07 |

| term | surface 4 |
|---|---|
| K | 0 |
| x^2 y^0 | -7.967900E-04 |
| x^0 y^2 | -3.981900E-04 |
| x^2 y^1 | -1.484400E-05 |
| x^0 y^3 | 4.552800E-06 |
| x^4 y^0 | -2.548300E-06 |
| x^2 y^2 | -5.221200E-06 |
| x^0 y^4 | -1.067600E-06 |
| x^4 y^1 | 2.791500E-06 |
| x^2 y^3 | -2.969200E-06 |
| x^0 y^5 | 6.496700E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 5 | 0 | 2.6868502 | -135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.054 | printed | image plane of the table of example X in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 7 um rms in the middle, up to 24 um at the middle of the sides of the picture and
  up to 23 um in its corners, for the full pupil. The rays close to the axis meet +0.038 mm from
  the image plane.
- Calculated focal length 9.222 mm in x and 9.222 mm in y, printed 8.94 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The text prints the full angle of the corner. The half angles in x and y are split from it for a
  picture of 4 by 3, with the short side in the plane of the drawing as the text says.
- The variable spaces are printed under exchanged labels: at the wide end d1 = 12.3435 and d2 =
  0.2000, at the telephoto end d1 = 3.79978 and d2 = 8.7426. Then the focal lengths are 4.58 and
  8.94 as the text prints.
- The table puts the tilt (1) in the line of surface 5. It belongs to the mirror, surface 3.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-x-wide, example-x-tele, example-x-wide-near, example-x-tele-near.
  They are the same lens.
- The table prints the coefficients of the mirror for axes that point the other way. All signs are
  changed here, and those of the terms with odd powers of y once more. Then the near picture is
  sharp.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
