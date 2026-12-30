# Eyepiece for a head-worn display with freeform prisms, 10.8 mm

- lens: US6201646B1/example-4
- source: US6201646B1
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 10.8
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
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.75 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.7183362 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.7984512 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.2811952 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.3972361 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -2.55 | air | surface 7 in the patent |
| 14 | sphere | infinity | 0 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -10.7396184 | 1.4924 / 57.6 | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 6.7124934 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | -8.7998284 | mirror | mirror inside the prism, surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | -1 | air | surface 13 in the patent |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 16 | surface 18 | surface 20 | surface 22 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0061446 | -0.01236 | -0.0061446 | 0.0038613 | 0.033454 | -0.01375 | 0.014353 | -0.012387 | 0.11143 |
| x^0 y^2 | -0.0065496 | -0.011879 | -0.0065496 | -0.0012607 | 0.044465 | -0.014913 | 0.0045162 | -0.020159 | 0.11347 |
| x^2 y^1 | -2.478900E-04 | -4.791300E-05 | -2.478900E-04 | 2.980200E-04 | -0.0041923 | -0.0081269 | -4.322300E-04 | 5.546300E-04 | -0.018307 |
| x^0 y^3 | -1.300100E-04 | -2.840800E-05 | -1.300100E-04 | 7.868500E-05 | -8.163900E-04 | -0.0016922 | -2.232800E-04 | 3.575700E-04 | -0.016991 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.37 | -4.31 | 0 | 0 | decenter first |
| 4 | 0 | -7.8218688 | 29.07 | 0 | 0 | decenter first |
| 6 | 0 | 4.0581099 | -29.07 | 0 | 0 | decenter first |
| 8 | 0 | 15.4258107 | 5.31 | 0 | 0 | decenter first |
| 10 | 0 | 12.3827864 | 68.12 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -13.78 | 0 | 0 | decenter first |
| 15 | 0 | 0 | 16.08 | 0 | 0 | decenter first |
| 17 | 0 | -2.0238322 | -34.97 | 0 | 0 | decenter first |
| 19 | 0 | 3.0300053 | -44.6 | 0 | 0 | decenter first |
| 21 | 0 | -3.2606778 | -11.03 | 0 | 0 | decenter first |
| 23 | 0 | 0 | -13.95 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.015 mm (rms diameter).
- Focal length: the text prints 11 mm once for Examples 1 to 4. For this example 10.8 mm was traced
  with a ray close to the axial ray (in y it is 11.60 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
