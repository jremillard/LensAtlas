# Eyepiece for a head-worn display with a freeform prism, 32.4 mm, 35 x 26.6 degrees

- lens: US6097542A/example-3
- source: US6097542A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 32.36
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, and a small display. The light is thrown to and fro inside
the prism, so the display can sit close to the head. By Olympus, from the patent "Optical system
having reflecting surface of non-rotationally symmetric surface configuration".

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
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.98 | air | stop, surface 1 in the patent |
| 2 | anamorphic asphere | y: -15.837, x: -17.686 | 16 | 1.5163 / 64.15 | surface 2 in the patent |
| 3 | anamorphic asphere | y: -20.701, x: -21.159 | 0.621 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 39.773447 | 1.5163 / 64.15 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -52.2775979 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -16.2272292 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4575 | 0.1536 | 1.156600E-05 | 2.857900E-10 | -3.552200E-11 | 4.811700E-16 | 0.66244 | -3.6631 | 0.37406 | -2.7926 |
| 3 | -0.096 | -0.0536 | 2.319600E-06 | 1.732200E-10 | 9.130000E-13 | -4.360700E-15 | 0.39109 | -1.754 | -0.73242 | 0.064705 |

| term | surface 5 | surface 7 | surface 9 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.010289 | -9.599000E-04 | -1.890100E-04 |
| x^0 y^2 | 0.007832 | -0.0026831 | -0.010141 |
| x^2 y^1 | 4.332200E-05 | 1.613800E-05 | 6.430500E-04 |
| x^0 y^3 | -5.969800E-05 | -5.162700E-06 | 2.179000E-04 |
| x^4 y^0 | -2.897200E-06 | -1.592700E-06 | -4.442600E-05 |
| x^2 y^2 | -2.002900E-06 | -1.649400E-06 | 2.010600E-06 |
| x^0 y^4 | -3.000100E-06 | 2.711300E-07 | -1.334000E-06 |
| x^4 y^1 | -5.565200E-08 | -2.276800E-08 | 6.128300E-07 |
| x^2 y^3 | -2.091400E-07 | -5.360600E-08 | -1.882800E-07 |
| x^0 y^5 | -1.567900E-08 | 4.552500E-09 | -2.370700E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.482 | -13.5 | 0 | 0 | decenter first |
| 6 | 0 | 3.7332224 | 24.94 | 0 | 0 | decenter first |
| 8 | 0 | -25.4157614 | 44.18 | 0 | 0 | decenter first |
| 10 | 0 | 27.9424172 | -28.42 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system, H = 1 mm | 32.36 | mm | 1.3 | printed | text, table of the values of the conditions |
| f_y | focal length in y | the same in y | 31.61 | mm | 1.3 | printed | text, table of the values of the conditions |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.008 mm (rms diameter).
- Focal length: the patent prints Fx7 = 32.36 mm and Fy6 = 31.61 mm, from a ray 1 mm beside the
  axial ray. Traced this way they are 33.21 mm and 32.42 mm. It is not known where the small
  difference comes from; the picture is sharp.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
