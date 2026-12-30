# Eyepiece for a head-worn display with freeform prisms, 10.47 mm

- lens: US6201646B1/example-1
- source: US6201646B1
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 10.47
- half_field_deg: 18.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display worn on the head. Two plastic prisms with free curved faces: the
one next to the display makes a picture between them, the other one is the magnifier. The table
runs backwards, from the eye to the display. By Olympus, from the patent "Image-forming optical
system and viewing optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.56), (0, -11.56), (15, 0), (15, 11.56),
  (15, -11.56).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.08 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.8164997 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.3513873 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.4227132 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 7.07 | air | surface 6 in the patent |
| 12 | sphere | infinity | 0 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 11.057557 | 1.4924 / 57.6 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -6.018332 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 9.9412586 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | air | surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 0.33 | air | surface 12 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.013577 | -0.016539 | -0.013577 | -0.019097 | 0.011323 | -0.01818 | 0.020414 | -0.07481 |
| x^0 y^2 | -0.0087508 | -0.014924 | -0.0087508 | -0.011262 | 0.039904 | -0.012034 | 0.01833 | -0.16377 |
| x^2 y^1 | -2.788400E-04 | -1.076500E-05 | -2.788400E-04 | 4.626100E-04 | 0.004817 | 2.642400E-04 | -6.565600E-04 | 1.937400E-04 |
| x^0 y^3 | -1.339500E-04 | 3.132600E-05 | -1.339500E-04 |  | -3.910300E-04 | -2.962300E-04 | -0.0011074 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.3 | -10.44 | 0 | 0 | decenter first |
| 4 | 0 | -8.3319164 | 32.05 | 0 | 0 | decenter first |
| 6 | 0 | 3.9754315 | -32.05 | 0 | 0 | decenter first |
| 8 | 0 | 6.3435958 | -66.09 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 16.51 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -7.59 | 0 | 0 | decenter first |
| 15 | 0 | -0.9790979 | 31.08 | 0 | 0 | decenter first |
| 17 | 0 | 2.9343278 | 47.2 | 0 | 0 | decenter first |
| 19 | 0 | -3.8647869 | 19.84 | 0 | 0 | decenter first |
| 21 | 0 | 0 | 2.04 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient of x^0 y^2 of free-form surface 5 as 0.012034. With it the
  picture is not sharp. With -0.012034 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.026 mm (rms diameter).
- Focal length: the text prints 11 mm once for Examples 1 to 4. For this example 10.47 mm was traced
  with a ray close to the axial ray (in y it is 10.82 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
