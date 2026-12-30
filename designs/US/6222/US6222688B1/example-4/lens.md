# Folded camera lens with freeform prism, 6 mm, F/2.8

- lens: US6222688B1/example-4
- source: US6222688B1
- example: Example 4, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.8
- half_field_deg: 30.3
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work. By Olympus,
from the patent "Decentered optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.143.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.15), (0, -19.15), (25.11, 0), (25.11,
  19.15), (25.11, -19.15), (-25.11, 0), (-25.11, 19.15), (-25.11, -19.15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 7 | 1.5254 / 55.8 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.2763347 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 6.443534 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.4555537 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 5.872821 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -9.2811396 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 6.4401876 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0 | air | surface 9 in the patent |
| 17 | sphere | infinity | 0.48 | air | surface 10 in the patent |
| 18 | sphere | infinity | 0.55 | 1.523 / 55 | surface 11 in the patent |
| 19 | sphere | infinity | 0.7 | air | surface 12 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.072564 | -0.022246 | 0.03208 | 0.0099382 | 0.0040039 | -0.021596 | 0.0014717 |
| x^1 y^1 |  | -0.0069778 | 0.0018755 | 0.018698 | 0.012534 | 0.0060019 | -0.0072278 |
| x^0 y^2 | -0.029165 | -0.018133 | 0.026992 | -0.004737 | 0.010658 | -0.01751 | 0.0043809 |
| x^3 y^0 |  | -1.451000E-04 | 1.928800E-04 | -2.607200E-04 | 8.282300E-05 | 1.474000E-04 | 2.278300E-04 |
| x^2 y^1 |  | -0.005794 | 0.0017004 | -0.0012928 | -6.650600E-04 | -5.251300E-04 | 0.0021856 |
| x^1 y^2 |  | -7.528900E-05 | 6.725500E-05 | -5.252100E-05 | 4.307100E-06 | 7.982600E-05 | 4.563300E-04 |
| x^0 y^3 |  | 0.0013781 | -2.586600E-04 | -0.0020405 | 4.202200E-04 | 3.380800E-04 | -5.298600E-04 |
| x^3 y^1 |  |  |  | 8.007300E-05 | 1.887200E-05 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -23 | 0 | 0 | decenter first |
| 5 | 0 | -3.9385423 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -2.7351179 | 23 | -23 | 0 | decenter first |
| 9 | 3.5916725 | 0 | 0 | 0 | 0 | decenter first |
| 11 | 2.4928646 | 0 | 24.8299718 | 21.0684554 | -9.4437073 | decenter first |
| 13 | 0 | 3.9272062 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 2.7429881 | -23.07 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.029 | printed | place of the image in the table |
| height_x | image height in x | (25.11, 0) | 2.812 | mm | 0.14 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 19.15) | 2.083 | mm | 0.17 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient of x^2 y^0 of free-form surface 6 as 0.021596. With it the
  picture is not sharp. With -0.021596 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.010 to
  0.038 mm (rms diameter).
- Focal length: the patent prints 6 mm. It is the picture height divided by the tangent of the field
  angle, which the rows height_x and height_y test. Traced with rays close to the axial ray it is
  6.14 mm in x and 6.35 mm in y.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
