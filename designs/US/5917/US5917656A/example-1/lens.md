# Eyepiece for a head-worn display with a freeform prism, 21.13 mm

- lens: US5917656A/example-1
- source: US5917656A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.13
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier. The display stands to the side, so the faces have no plane of
symmetry. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Decentered optical system".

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
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.27), (0, -15.27), (20, 0), (20, 15.27),
  (20, -15.27), (-20, 0), (-20, 15.27), (-20, -15.27).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.516 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 7.4819235 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.305175 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 5.9388598 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.6813284 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0080638 | -0.011841 | -0.0080638 | -0.012496 |
| x^1 y^1 | 6.652400E-04 |  | 6.652400E-04 |  |
| x^0 y^2 | -0.004557 | -0.0096338 | -0.004557 | -0.027683 |
| x^2 y^1 | -1.177600E-04 | 2.746900E-05 | -1.177600E-04 | 7.683000E-04 |
| x^1 y^2 | 3.167200E-05 |  | 3.167200E-05 |  |
| x^0 y^3 | -2.020900E-04 | -4.102800E-05 | -2.020900E-04 | -0.0012021 |
| x^4 y^0 | 7.867100E-07 | -2.769300E-06 | 7.867100E-07 | 1.251000E-04 |
| x^2 y^2 | 1.887300E-06 | -6.353400E-07 | 1.887300E-06 | 2.929700E-04 |
| x^0 y^4 | -3.297300E-06 | 8.670000E-07 | -3.297300E-06 | 1.331600E-04 |
| x^4 y^1 |  | -8.954100E-08 |  | 1.288500E-06 |
| x^2 y^3 |  | -2.498600E-07 |  | -3.035100E-06 |
| x^0 y^5 |  | -1.732500E-08 |  | -2.339100E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.399 | -4.55 | 5.45 | 0 | decenter first |
| 4 | -0.4586847 | -9.9326094 | 28.4084962 | -4.7969708 | 2.5898364 | decenter first |
| 6 | -0.254 | 5.1937273 | -28.3 | 5.45 | 0 | decenter first |
| 8 | 1.6885778 | 7.8976176 | -53.5550369 | 5.7024594 | -4.4355435 | decenter first |
| 10 | 0.0294922 | -0.0605056 | 11.128961 | 5.0814369 | -6.1437499 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (20, 0) | 7.275 | mm | 0.36 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 15.27) | 5.6 | mm | 0.58 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.057 to
  0.213 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.13 mm was traced with a ray close to
  the axial ray (in y it is 21.30 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The patent prints the coefficient of x^2 y of free-form surface 2 as 2.7469e-6. Examples 2 and 4
  have the same number with e-5, and with e-5 the picture is sharper here too, so e-5 is used. The
  difference is small.
