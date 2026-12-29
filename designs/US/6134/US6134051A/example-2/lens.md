# Eyepiece for a head-worn display with a freeform prism, 25.74 mm

- lens: US6134051A/example-2
- source: US6134051A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.74
- half_field_deg: 20.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a reflecting display worn on the head. One plastic prism with free curved faces
folds the light and works as the magnifier, and the lamp shines on the display through the same
prism. The lamp side of the patent is left out here. The table runs backwards, from the eye to the
display. By Olympus, from the patent "Optical system for image observation".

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
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.55), (0, -12.55), (16.5, 0), (16.5, 12.55),
  (16.5, -12.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.25 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -168.57 | 11.6858788 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -16.0469805 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -168.57 | 10.5197681 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.0879393 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 9.294100E-07 | -1.650900E-09 |
| 7 | 0 | 9.294100E-07 | -1.650900E-09 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.007868 | -0.0065166 |
| x^0 y^2 | -0.0075328 | -0.012256 |
| x^2 y^1 | 2.186600E-05 | 5.702000E-05 |
| x^0 y^3 | 6.180700E-05 | -2.067300E-04 |
| x^4 y^0 | 2.486300E-07 | -5.902800E-05 |
| x^2 y^2 | 4.536500E-07 | -2.122400E-06 |
| x^0 y^4 | 5.943300E-07 |  |
| x^4 y^1 | 4.923200E-08 | 4.965200E-06 |
| x^2 y^3 | 1.185700E-07 | -1.723500E-06 |
| x^0 y^5 | -6.141300E-09 | 1.787500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.19 | -21.22 | 0 | 0 | decenter first |
| 4 | 0 | -11.8426659 | 30.07 | 0 | 0 | decenter first |
| 6 | 0 | 4.3935083 | -30.07 | 0 | 0 | decenter first |
| 8 | 0 | 10.6547914 | -68.83 | 0 | 0 | decenter first |
| 10 | 0 | -2.3626956 | 16.92 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (16.5, 0) | 7.2 | mm | 0.36 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 12.55) | 5.35 | mm | 0.43 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.114 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.74 mm was traced with a ray close to
  the axial ray (in y it is 23.39 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The text prints full angles.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
