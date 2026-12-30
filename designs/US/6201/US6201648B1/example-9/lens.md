# Folded camera lens with a freeform prism, 33.6 mm, 24 x 16.7 degrees

- lens: US6201648B1/example-9
- source: US6201648B1
- example: Example 9, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 33.5909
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
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 10 | 1.5163 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.0710678 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -7.0710678 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -20 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0011629 | -0.00591 | -0.0045073 | -0.019783 |
| x^0 y^2 | -0.0025583 | -0.0025807 | -0.0029513 | -0.019093 |
| x^2 y^1 |  | 3.319600E-05 | -1.066300E-05 |  |
| x^0 y^3 | 3.634000E-04 | -7.425300E-06 | -1.059800E-04 | -7.349400E-04 |
| x^4 y^0 | 8.219600E-05 | 1.998800E-05 | -9.143500E-06 | -4.595100E-06 |
| x^2 y^2 | 3.101200E-05 | -3.514900E-07 | 7.723800E-07 | -5.541700E-05 |
| x^0 y^4 | 3.253500E-05 | 3.246600E-07 | -2.856800E-06 | -9.678600E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 5 | 0 | 7.0710678 | -90 | 0 | 0 | decenter first |
| 7 | 0 | 7.0710678 | 45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 13.68 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 33.59086 | mm | 1.5 | printed | table of the example, FX and FY |
| f_y | focal length in y | the same in y | 31.39717 | mm | 2.3 | printed | table of the example, FX and FY |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.014 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
