# Zoom lens with two mirrors that change shape, telephoto end, example H

- lens: US6618209B2/example-h-tele
- source: US6618209B2
- example: example H, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 4.48
- half_field_deg: 17.1
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for digital cameras by Olympus in which no lens moves. The first mirror stands between
the two front lenses, the second one behind the last lens. Voltages bend both into round aspheres,
and this changes the focal length and keeps the picture sharp. This file has the lens at the
telephoto end.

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.45.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.48), (0, -10.48), (13.85, 0), (13.85,
  10.48), (13.85, -10.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.51633 / 64.14 | surface 1 in the patent |
| 2 | sphere | 8.4105 | 5.5 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -175.10236 | -2.8284271 | mirror | mirror that changes its shape, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 3.2414 | 3.2454 | 1.883 / 40.76 | surface 4 in the patent |
| 7 | sphere | 1.5926 | 0.8213 | air | surface 5 in the patent |
| 8 | sphere | infinity | 0.2 | air | stop, surface 6 in the patent |
| 9 | sphere | 32.9618 | 7.0342 | 1.84666 / 23.78 | surface 7 in the patent |
| 10 | sphere | 11.5062 | 2.7774 | 1.51633 / 64.14 | surface 8 in the patent |
| 11 | sphere | -4.4027 | 1.8078 | air | surface 9 in the patent |
| 12 | sphere | 36.1618 | 1.2403 | 1.72916 / 54.68 | surface 10 in the patent |
| 13 | sphere | -13.6093 | 4.1642 | air | surface 11 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | 91.42433 | -4.5398156 | mirror | mirror that changes its shape, surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.716800E-04 | -3.098500E-05 | 1.121900E-06 | -7.081100E-27 |
| 15 | 0 | -4.502800E-04 | 5.591600E-05 | -2.494900E-06 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -2.8284271 | 135 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 34.372 | 0 | 0 | decenter first |
| 16 | 0 | 3.105219 | -145.628 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.29 | printed | image plane of the table of example H in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 25 um rms in the middle, up to 72 um at the middle of the sides of the picture and
  up to 86 um in its corners, for the full pupil. The rays close to the axis meet -0.220 mm from
  the image plane.
- Calculated focal length 6.491 mm in x and 7.184 mm in y, printed 6.49 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The text prints an image height of 2 mm. The half angles in x and y belong to this corner of a
  picture of 4 by 3.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-h-wide, example-h-tele. They are the same lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
