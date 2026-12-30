# Eyepiece for a head-worn display with a half mirror and a concave mirror, 25.02 mm

- lens: US5812100A/example-5
- source: US5812100A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.02
- half_field_deg: 21.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. A cemented block of plastic with a half mirror inside:
the light of the display goes through the half mirror to a curved mirror, comes back, and is
turned by the half mirror to the eye. The table runs backwards, from the eye to the display. By
Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the axis and the angle of the half mirror. After the mirror the
  axis is turned by twice this angle.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.5), (0, -13.5), (17.5, 0), (17.5, 13.5),
  (17.5, -13.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, surface 1 in the patent |
| 2 | sphere | 67.22728 | 13.5 | 1.5254 / 56.3 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -9.5459415 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | 81.74063 | 23 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | even asphere | infinity | 5.902159 | air | surface 5 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 2.991710E-15 |
| 7 | 0 | 5.878530E-06 | 8.374410E-08 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -9.5459415 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The field is the one that the patent calls the good image formation field. The picture reaches
  further out, but its edge is made dark and unsharp on purpose.
- Surface 3 is the half mirror, met in reflection. The light goes through it once more between
  surfaces 4 and 5; both sides have the same glass, so that pass has no row.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.026 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.02 mm was traced with a ray close to
  the axial ray (in y it is 25.02 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
