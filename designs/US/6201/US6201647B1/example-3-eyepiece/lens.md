# Video helmet eyepiece beside the axis, 20 x 40 degrees

- lens: US6201647B1/example-3-eyepiece
- source: US6201647B1
- example: Example 3, table 5
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 22.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Minolta. The eye does not look along the axis of the lens but
beside it. That leaves room on the same side for a second set of lenses, which throws the picture
onto a small reflecting screen through the same lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the shift of the first lens surface against the middle of the pupil (XDE, YDE,
  ZDE), and in example 6 also a tilt ADE. The later surfaces share the axis of the first one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18), (0, -18), (9, 0), (9, 18), (9, -18).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, sphere with the radius -31.451.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 21.975 | 19.397 | 1.535 / 65.81 | surface 2 in the patent |
| 4 | even asphere | 31.854 | 0.1 | air | surface 3 in the patent |
| 5 | sphere | 27.386 | 1 | 1.847 / 23.8 | surface 4 in the patent |
| 6 | sphere | 14.879 | 16.803 | 1.62 / 60.3 | surface 5 in the patent |
| 7 | even asphere | -61.994 | 7.701 | air | surface 6 in the patent |
| 8 | sphere | -31.451 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5817 | -7.293000E-07 | -1.681000E-08 | 2.310000E-11 | -8.658000E-15 |
| 4 | -1.985e+07 | 6.040000E-06 | -5.066000E-08 | 1.047000E-10 | -6.469000E-14 |
| 7 | -0.08732 | 1.851100E-05 | 7.834000E-08 | -4.007000E-10 | 1.891000E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -8 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 7.701 | mm | 0.15 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Table 6 uses the same lens as projector: the pupil then has 2 mm, and the lens is shifted by +12
  mm in y instead of -8. Traced, that works too.
- Traced: light that fills the pupil meets on the screen within 0.01 to 0.06 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
