# 2x zoom lens with three mirrors that change shape, telephoto end, example J

- lens: US6618209B2/example-j-tele
- source: US6618209B2
- example: example J, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 9.33
- f_number: 8.34
- half_field_deg: 16.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for digital cameras by Olympus in which no lens moves. Three thin mirrors between the
lenses turn the light by 90 degrees each. Voltages bend them into free-form shapes, and this
changes the focal length and keeps the picture sharp. This file has the lens at the telephoto end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. One coordinate
  break tilts the axes to the mirror, and the next one turns them on by the same angle. The axes
  do not turn around at a mirror, so after an odd number of mirrors the light runs against z and
  thicknesses are negative. The printed radii follow the same rule.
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

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.2), (0, -10.2), (13.5, 0), (13.5, 10.2),
  (13.5, -10.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 188.01 | 4.86 | 1.7093 / 54.3 | surface 1 in the patent |
| 2 | even asphere | 3.68 | 7 | air | surface 2 in the patent |
| 3 | sphere | -16.52 | 5 | 1.5268 / 65.8 | surface 3 in the patent |
| 4 | sphere | -7.53 | 4 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.5355339 | mirror | mirror that changes its shape, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -0.5 | air | stop, surface 6 in the patent |
| 9 | even asphere | -9.14 | -2 | 1.4875 / 70.2 | surface 7 in the patent |
| 10 | sphere | -728.98 | -4 | air | surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 2.8284271 | mirror | mirror that changes its shape, surface 9 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 118.6 | 1.95 | 1.4875 / 70.2 | surface 10 in the patent |
| 15 | sphere | -5.57 | 4.53 | 1.8467 / 23.8 | surface 11 in the patent |
| 16 | sphere | -26.99 | 4 | air | surface 12 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -2.8284271 | mirror | mirror that changes its shape, surface 13 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | -9.15 | -3 | 1.5263 / 65.9 | surface 14 in the patent |
| 21 | even asphere | 12.33 | -1 | air | surface 15 in the patent |
| 22 | sphere | infinity | -0.8 | 1.5163 / 64.1 | surface 16 in the patent |
| 23 | sphere | infinity | -1.8 | 1.5477 / 62.8 | surface 17 in the patent |
| 24 | sphere | infinity | -0.5 | air | surface 18 in the patent |
| 25 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 19 in the patent |
| 26 | sphere | infinity | -1 | air | surface 20 in the patent |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.023600E-04 | -2.472100E-04 | 1.929300E-05 | -1.732000E-06 |
| 9 | 0 | 4.722100E-06 | 2.536800E-06 | -2.045700E-07 | 6.285600E-09 |
| 21 | 0 | -5.770600E-04 | 1.645500E-05 | -2.767100E-06 | 9.551300E-08 |

| term | surface 6 | surface 12 | surface 18 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.011656 | -0.025101 | 0.0074185 |
| x^0 y^2 | -9.198500E-04 | 0.0017952 | 0.017664 |
| x^2 y^1 | 4.666400E-05 | -0.0013478 | -8.081000E-04 |
| x^0 y^3 | 4.072900E-05 | 2.225900E-04 | 5.197600E-04 |
| x^4 y^0 | 3.460700E-06 | 4.143500E-06 | -4.707200E-05 |
| x^2 y^2 | -2.187900E-06 | -9.263900E-05 | -1.854600E-04 |
| x^0 y^4 | -1.028500E-06 | 8.787200E-06 | 2.789900E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 3.5355339 | 45 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 13 | 0 | 2.8284271 | -45 | 0 | 0 | decenter first |
| 17 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 19 | 0 | -2.8284271 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.14 | printed | image plane of the table of example J in text.md |
| f | focal length, mean of x and y | middle of the picture | 9.33 | mm | 0.093 | printed | text, description of example J |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 14 um rms in the middle, up to 13 um at the middle of the sides of the picture and
  up to 14 um in its corners, for the full pupil. The rays close to the axis meet -0.104 mm from
  the image plane.
- Calculated focal length 9.381 mm in x and 9.410 mm in y, printed 9.33 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The heading FFS3 stands twice in the table. The first block belongs to FFS1, the first mirror.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-j-wide, example-j-tele. They are the same lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
