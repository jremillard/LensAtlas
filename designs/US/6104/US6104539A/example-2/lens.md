# Eyepiece for a head-worn display with a freeform prism, 25.54 mm

- lens: US6104539A/example-2
- source: US6104539A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.54
- half_field_deg: 21.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier, and the light source for the display can shine through the same
prism. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Decentered prism optical system".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.2), (0, -13.2), (17.4, 0), (17.4, 13.2),
  (17.4, -13.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.479 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 11.9821144 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -15.7925636 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.8162396 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.3030173 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 200 | air | surface 6 in the patent |
| 12 | sphere | infinity | -200 | air | stop, surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0035979 | -0.0082738 | -0.0035979 | -0.0094815 |
| x^0 y^2 | -7.076100E-04 | -0.0066776 | -7.076100E-04 | -0.0037583 |
| x^2 y^1 | -2.841800E-05 | 5.349100E-06 | -2.841800E-05 | -1.935300E-04 |
| x^4 y^0 | 2.799900E-06 | -5.763900E-07 | 2.799900E-06 | 6.366400E-05 |
| x^2 y^2 | -2.031600E-07 | -1.896200E-06 | -2.031600E-07 | 1.071900E-04 |
| x^0 y^4 | -2.248900E-08 | -6.975800E-07 | -2.248900E-08 | 5.266800E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.903 | -14.7 | 0 | 0 | decenter first |
| 4 | 0 | -11.3221563 | 26.71 | 0 | 0 | decenter first |
| 6 | 0 | 4.7283426 | -26.71 | 0 | 0 | decenter first |
| 8 | 0 | 8.3294508 | -50.57 | 0 | 0 | decenter first |
| 10 | 0 | -1.0079623 | 10.83 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.156 mm (rms diameter).
- Focal length: the text prints 25 mm for every example. For this example 25.54 mm was traced with a
  ray close to the axial ray (in y it is 25.07 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- Fields: the patent prints an image height of 20 mm and no angle. Read as the diagonal of a 4:3
  display, it gives the angles used here with the traced focal length.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The patent names the first coefficient of free-form surface 3 C_3, a tilt term. Its number is the
  one of C_5 (y^2) in Example 1, and all other surfaces begin with C_5, so it is read as C_5.
- Except for the x^4 term of free-form surface 1 (2.7999e-6 here, 2.7999e-8 in Example 1) the table
  is the one of Example 1. One of the two is probably a misprint; both give a sharp picture, so each
  is kept as printed.
