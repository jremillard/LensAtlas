# Eyepiece for a head-worn display with one thick aspheric lens, 20.73 mm

- lens: US6130784A/example-1
- source: US6130784A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 20.73
- half_field_deg: 17.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic lens with two aspheric faces, 23 mm thick,
that is also a prism for the light of the lamp. The table runs backwards, from the eye to the
display. By Olympus, from the patent "Resolution enhancing image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the axis.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.3), (0, -15.3), (14, 0), (14, 10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, surface 1 in the patent |
| 2 | even asphere | 12.74 | 23 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | even asphere | -28.39 | 7.41 | air | surface 3 in the patent |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.398600E-05 | -7.508700E-07 |
| 3 | 0 | 3.549500E-04 | -2.551500E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed field is 40 x 30.6 degrees. The light spots are good up to about 15 degrees from the
  axis (0.04 to 0.2 mm). At 20 degrees they are 0.8 mm wide, and some rays to the corners miss the
  second face. No single misprint was found that explains it, so all numbers are as printed, and
  the fields here stay inside.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.046 to
  0.163 mm (rms diameter).
- Focal length: the patent prints none for this example. 20.73 mm was traced with a ray close to
  the axial ray (in y it is 20.73 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
