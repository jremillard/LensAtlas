# Folded camera lens with a freeform prism, 41.0 mm, 40 x 30 degrees

- lens: US6201648B1/example-13
- source: US6201648B1
- example: Example 13, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40.97
- half_field_deg: 24.3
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
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15), (0, -15), (20, 0), (20, 15), (20, -15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.23 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 10.015 | 1.5254 / 56.25 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -29.8010476 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -53.3901371 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 10.015 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 7.1952334 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 8 | surface 10 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0072551 | 3.613600E-04 | 0.0072551 | 3.613600E-04 |
| x^0 y^2 | 0.0010924 | -6.710200E-04 | 0.0010924 | -6.710200E-04 |
| x^2 y^1 | 1.020200E-05 | -5.996700E-06 | 1.020200E-05 | -5.996700E-06 |
| x^0 y^3 | -1.168100E-05 | -1.303500E-05 | -1.168100E-05 | -1.303500E-05 |
| x^4 y^0 | -5.831200E-07 | 1.477600E-07 | -5.831200E-07 | 1.477600E-07 |
| x^2 y^2 | -8.116400E-07 | 1.136200E-06 | -8.116400E-07 | 1.136200E-06 |
| x^0 y^4 | 1.060600E-06 | 2.863900E-07 | 1.060600E-06 | 2.863900E-07 |
| x^4 y^1 | 2.579000E-08 | -2.389200E-07 | 2.579000E-08 | -2.389200E-07 |
| x^2 y^3 | 1.002900E-08 | -3.441300E-08 | 1.002900E-08 | -3.441300E-08 |
| x^0 y^5 | -9.277900E-09 | 3.766400E-09 | -9.277900E-09 | 3.766400E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 53.34 | 0 | 0 | decenter first |
| 5 | 0 | 40.0304956 | -110.79 | 0 | 0 | decenter first |
| 7 | 0 | -5.2101886 | 57.45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 53.34 | 0 | 0 | decenter first |
| 11 | 0 | 9.6672239 | -34.23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.018 to
  0.531 mm (rms diameter).
- Focal length: the patent prints 34.3643 mm in x and 31.4961 mm in y. The trace gives 40.970 mm
  and 43.455 mm, and the picture is sharp, so the printed values are not compared.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
