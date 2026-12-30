# Objective lens with a freeform face, 36.2 mm

- lens: US6201648B1/example-3
- source: US6201648B1
- example: Example 3, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 35.5619
- half_field_deg: 14.5
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a camera or for a display in front of the eye. A prism with free curved faces folds the
light. By Olympus, from the patent "Optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.35), (0, -8.35), (12, 0), (12, 8.35), (12,
  -8.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 3 | 1.5163 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -11.903 | 37.0720151 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.016675 |
| x^0 y^2 | -0.016641 |
| x^2 y^1 | 3.566400E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.42 | 0 | 0 | decenter first |
| 5 | 0 | 2.3554101 | -11.42 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 35.5619 | mm | 0.9 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 35.2237 | mm | 1.3 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 1.5 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 0.97 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.011 to
  0.059 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
