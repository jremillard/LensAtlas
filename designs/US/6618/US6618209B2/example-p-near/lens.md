# Camera lens with a mirror that changes shape for focusing, near object, example P

- lens: US6618209B2/example-p-near
- source: US6618209B2
- example: example P, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 4.49
- f_number: 2.78
- half_field_deg: 34.8
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens by Olympus. A thin mirror between the front and the rear lens group turns the light
by 90 degrees. It is flat for far objects. A voltage bends it to focus on near ones, so no lens
has to move. This file has the lens with the mirror for an object at 200 mm.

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
- Stop: surface 8.
- Entrance pupil diameter 1.62.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.67), (0, -22.67), (29.12, 0), (29.12,
  22.67), (29.12, -22.67).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 15.6075 | 0.8002 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 5.1199 | 1.4597 | air | surface 2 in the patent |
| 3 | sphere | 30.3986 | 0.8004 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 7.5347 | 4.1718 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.9229481 | mirror | mirror that changes its shape, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | 0.336 | air | stop, surface 6 in the patent |
| 9 | sphere | 626.6718 | 2.1758 | 1.6968 / 55.53 | surface 7 in the patent |
| 10 | even asphere | -8.6614 | 3.6686 | air | surface 8 in the patent |
| 11 | sphere | 5.0635 | 3.3883 | 1.61272 / 58.72 | surface 9 in the patent |
| 12 | sphere | -18.3551 | 0.8253 | 1.80518 / 25.42 | surface 10 in the patent |
| 13 | sphere | 4.099 | 0.8955 | air | surface 11 in the patent |
| 14 | sphere | 15.5062 | 2.5511 | 1.58913 / 61.14 | surface 12 in the patent |
| 15 | even asphere | -6.9955 | 0.5731 | air | surface 13 in the patent |
| 16 | sphere | infinity | 1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | infinity | 1.29 | 1.54771 / 62.84 | surface 15 in the patent |
| 18 | sphere | infinity | 0.8 | air | surface 16 in the patent |
| 19 | sphere | infinity | 0.75 | 1.51633 / 64.14 | surface 17 in the patent |
| 20 | sphere | infinity | 1.151 | air | surface 18 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.347800E-04 | -1.010800E-06 | 2.461400E-07 | 0 |
| 15 | 0 | 0.0011406 | -1.516400E-05 | 4.012500E-06 | -3.189700E-07 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | -6.265200E-04 |
| x^0 y^2 | -3.163200E-04 |
| x^2 y^1 | -8.970600E-06 |
| x^0 y^3 | -3.843300E-06 |
| x^4 y^0 | 1.112500E-05 |
| x^2 y^2 | 4.813500E-06 |
| x^0 y^4 | 1.972200E-06 |
| x^4 y^1 | 3.091500E-06 |
| x^2 y^3 | 1.335200E-06 |
| x^0 y^5 | 9.303900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 4.9229481 | -135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.02 | printed | image plane of the table of example P in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 2 um rms in the middle, up to 11 um at the middle of the sides of the picture and
  up to 29 um in its corners, for the full pupil. The rays close to the axis meet +0.008 mm from
  the image plane.
- Calculated focal length 4.509 mm in x and 4.509 mm in y, printed 4.49 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The text prints the full angle of the corner. The half angles in x and y are split from it for a
  picture of 4 by 3, with the short side in the plane of the drawing as the text says.
- The last space is printed 0.1510. Right is 1.1510: then the picture is sharp in the printed
  place.
- The text gives a focal length of 4.90 mm, F/2.85 and 66.3 degrees for example P and 4.49 mm,
  F/2.78 and 69.7 degrees for example Q. The tables show that the two sets are exchanged. The
  right ones stand here.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-p, example-p-near. They are the same lens.
- The table prints the coefficients of the mirror for axes that point the other way. All signs are
  changed here, and those of the terms with odd powers of y once more. Then the near picture is
  sharp.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
