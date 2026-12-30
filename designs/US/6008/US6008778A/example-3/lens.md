# Eyepiece for a head-worn display with a freeform prism, 28.73 mm

- lens: US6008778A/example-3
- source: US6008778A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 28.73
- half_field_deg: 40.9
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces in front of
the eye. Two displays, one above and one below, each show one half of a wide picture; the file has
the way of the light to one of them. The table runs backwards, from the eye to the display. By
Olympus, from the patent "Visual display apparatus".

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
  with c = 1/radius. The patent numbers the coefficients C_j by the power of the whole term and
  then by the power of x: C_5 (y²), C_6 (yx), C_7 (x²), C_8 (y³), C_9 (y²x), C_10 (yx²), C_11 (x³)
  and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, -20), (0, 0), (0, -40), (12, -20), (12, 0), (12, -40).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.683 | air | surface 1 in the patent |
| 2 | XY polynomial | infinity | 20.733 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -19.4627691 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 20.733 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.6333444 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0039301 | -0.0072327 | -0.0039301 | -0.0072327 |
| x^0 y^2 | -0.0016334 | -0.0061383 | -0.0016334 | -0.0061383 |
| x^2 y^1 |  | 2.474400E-06 |  | -2.474400E-06 |
| x^0 y^3 |  | -1.092000E-05 |  | 1.092000E-05 |
| x^4 y^0 | 5.349400E-06 | -4.287200E-07 | 5.349400E-06 | -4.287200E-07 |
| x^2 y^2 | 2.814400E-07 | -3.632800E-07 | 2.814400E-07 | -3.632800E-07 |
| x^0 y^4 | 2.399600E-07 | -3.973100E-07 | 2.399600E-07 | -3.973100E-07 |
| x^6 y^0 | 2.177300E-08 |  | 2.177300E-08 |  |
| x^2 y^4 | -3.119100E-10 |  | -3.119100E-10 |  |
| x^0 y^6 | -1.291000E-10 |  | -1.291000E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 20.16 | 0 | 0 | decenter first |
| 5 | 0 | -7.1454817 | -20.16 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -20.16 | 0 | 0 | decenter first |
| 9 | 0 | 19.6218792 | -22.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop in the direction of the middle of the half picture meets the display, distance from its middle | (0, -20) | 0 | mm | 0.02 | printed | place of the display in the table and field angle of one display in the text |
| f_y | focal length in y | H / sin of the angle between the ray at height H and the axial ray behind the system | 27.427 | mm | 0.047 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One display shows half of the picture, 40 degrees of it in y. So the ray that goes to the middle
  of the display comes in at 20 degrees, and the ray straight ahead goes to its edge. The other
  display stands on the other side of the plane of symmetry, with the parts of surfaces 2 and 3
  exchanged.
- The patent prints a focal length in x of 28.474 mm; the table gives 28.73 mm. In y it prints
  27.427 mm and the table gives 27.46 mm. One digit of a coefficient of x² or x²y² may be
  misprinted, but more than one change would explain it, so all numbers are as printed.
- The patent does not print the width of the picture. The field of 12 degrees in x was chosen for
  this file.
- In the table the power of ten of C_23 of surface 1 is printed behind C_29, "-1.2910 x ...
  10^-10". It belongs to C_23.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.053 to
  0.737 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
