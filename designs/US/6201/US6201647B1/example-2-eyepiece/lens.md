# Video helmet eyepiece beside the axis, 40 x 50 degrees

- lens: US6201647B1/example-2-eyepiece
- source: US6201647B1
- example: Example 2, table 3
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 30.6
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.5), (0, -22.5), (18, 0), (18, 22.5), (18,
  -22.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 30.037 | 5 | 1.75 / 50 | surface 2 in the patent |
| 4 | sphere | 128.107 | 0.5 | air | surface 3 in the patent |
| 5 | even asphere | 13691.239 | 3.846 | 1.822 / 27.14 | surface 4 in the patent |
| 6 | even asphere | -28.271 | 5.17 | air | surface 5 in the patent |
| 7 | sphere | 186.957 | 1 | 1.847 / 23.8 | surface 6 in the patent |
| 8 | sphere | 24.143 | 20.285 | 1.75 / 50 | surface 7 in the patent |
| 9 | even asphere | -25.509 | 14.199 | air | surface 8 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4557 | -1.789000E-06 | -5.019000E-08 | 6.971000E-11 | -2.216000E-14 |
| 5 | 161100 | 3.867000E-05 | -3.707000E-08 | 2.498000E-11 | -2.251000E-14 |
| 6 | -4.261e+07 | 4.583000E-05 | -8.942000E-08 | 7.670000E-11 | -3.552000E-14 |
| 9 | -9.259 | -1.544000E-05 | 2.483000E-08 | -6.585000E-12 | 1.234000E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -9 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 14.199 | mm | 0.2 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Table 4 uses the same lens as projector: the pupil then has 2 mm, and the lens is shifted by +13
  mm in y instead of -9. Traced, that works too.
- Traced: light that fills the pupil meets on the screen within 0.07 to 0.23 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
