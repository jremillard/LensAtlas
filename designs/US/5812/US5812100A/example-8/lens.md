# Eyepiece for a head-worn display, cemented doublet, 21.86 mm

- lens: US5812100A/example-8
- source: US5812100A
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.86
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, a cemented doublet. The table runs backwards, from the
eye to the display. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the axis.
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, surface 1 in the patent |
| 2 | sphere | 18.04461 | 5 | 1.84666 / 23.9 | surface 2 in the patent |
| 3 | sphere | 12.03621 | 8 | 1.62041 / 60.3 | surface 3 in the patent |
| 4 | even asphere | -29.43062 | 15.050168 | air | surface 4 in the patent |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -1 | 5.003690E-05 | -2.610380E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The field is the one that the patent calls the good image formation field, for the 0.7-inch
  display. The picture reaches further out, but its edge is made dark and unsharp on purpose.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.011 to
  0.028 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.86 mm was traced with a ray close to
  the axial ray (in y it is 21.86 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
