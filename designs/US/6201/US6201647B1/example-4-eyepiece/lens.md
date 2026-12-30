# Video helmet eyepiece beside the axis, 60 x 40 degrees

- lens: US6201647B1/example-4-eyepiece
- source: US6201647B1
- example: Example 4, table 7
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 34.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Minolta. The eye does not look along the axis of the lens but
beside it. That leaves room on the same side for a second set of lenses, which throws the picture
onto a small reflecting screen through the same lens. The light goes through the lenses to a
hollow mirror and back through them, so each lens works twice. Some faces have different shapes
along and across.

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
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18), (0, -18), (27, 0), (27, 18), (27, -18).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, sphere with the radius -91.062.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.457 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -3006000, x: -148.216 | 16.014 | 1.754 / 47.35 | surface 2 in the patent |
| 4 | anamorphic asphere | y: -226.647, x: -146.362 | 33.481 | air | surface 3 in the patent |
| 5 | anamorphic asphere | y: -109.114, x: -121.773 | 2.048 | 1.545 / 47.14 | surface 4 in the patent |
| 6 | anamorphic asphere | y: -117.46, x: -117.829 | -2.048 | mirror | surface 5 in the patent |
| 7 | anamorphic asphere | y: -109.114, x: -121.773 | -33.481 | air | surface 6 in the patent |
| 8 | anamorphic asphere | y: -226.647, x: -146.362 | -16.014 | 1.754 / 47.35 | surface 7 in the patent |
| 9 | anamorphic asphere | y: -3006000, x: -148.216 | -3.457 | air | surface 8 in the patent |
| 10 | sphere | -91.062 |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 8.917 | 3.45e+09 | -2.511000E-08 | -2.613000E-13 | -6.402000E-15 | 4.553000E-24 | 5.289 | -11.999 | 1.056 | -17.301 |
| 4 | 5.284 | -1 | -3.593000E-07 | -2.107000E-12 | -2.856000E-14 | -9.507000E-19 | -0.5028 | -3.485 | -1.202 | -0.123 |
| 5 | 5.111 | -0.09982 | -7.329000E-08 | 7.110000E-14 | -4.442000E-15 | 6.537000E-24 | -0.877 | -7.185 | -1.022 | 5.503 |
| 6 | 1.83 | 0.2038 | -7.954000E-08 | 4.164000E-12 | -1.045000E-18 | -1.190000E-19 | 0.4525 | 0.3462 | 5.865 | 0.097944 |
| 7 | 5.111 | -0.09982 | -7.329000E-08 | 7.110000E-14 | -4.442000E-15 | 6.537000E-24 | -0.877 | -7.185 | -1.022 | 5.503 |
| 8 | 5.284 | -1 | -3.593000E-07 | -2.107000E-12 | -2.856000E-14 | -9.507000E-19 | -0.5028 | -3.485 | -1.202 | -0.123 |
| 9 | 8.917 | 3.45e+09 | -2.511000E-08 | -2.613000E-13 | -6.402000E-15 | 4.553000E-24 | 5.289 | -11.999 | 1.056 | -17.301 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -35 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 3.457 | mm | 0.67 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: DP of the mirror (surface 5 of the patent) is printed as 0.97944. A zero is lost: with
  0.097944 the light is sharp over the whole field, as printed a third of the rays miss the lens.
  The sister lenses have 0.1341 and 0.01144.
- Table 8 uses the same lens as projector: the pupil then has 4 mm, and the lens is shifted by +35
  mm in y instead of -35. Traced, that works too.
- Traced: light that fills the pupil meets on the screen within 0.09 to 0.61 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
