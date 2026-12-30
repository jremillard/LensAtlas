# Video helmet eyepiece beside the axis, 60 x 40 degrees

- lens: US6201647B1/example-6-eyepiece
- source: US6201647B1
- example: Example 6, table 11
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
- Image: surface 11, sphere with the radius -109.211.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.757 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 1554000, x: -322.8206 | 13 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | anamorphic asphere | y: -311.948, x: -103.358 | 29.734 | air | surface 3 in the patent |
| 5 | anamorphic asphere | y: -115.312, x: -131.251 | 4.509 | 1.569 / 42.3 | surface 4 in the patent |
| 6 | anamorphic asphere | y: -122.281, x: -144.042 | -4.509 | mirror | surface 5 in the patent |
| 7 | anamorphic asphere | y: -115.312, x: -131.251 | -29.734 | air | surface 6 in the patent |
| 8 | anamorphic asphere | y: -311.948, x: -103.358 | -13 | 1.487 / 70.4 | surface 7 in the patent |
| 9 | anamorphic asphere | y: 1554000, x: -322.8206 | -6.9510755 | air | surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -109.211 |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.334 | 1.123e+09 | -2.558000E-08 | -2.959000E-13 | -4.342000E-15 | 8.358000E-24 | 5.621 | -12.283 | 0.938 | -18.734 |
| 4 | 0.9425 | 12.517 | -3.993000E-07 | -4.379000E-12 | -6.744000E-15 | -2.664000E-18 | -0.4249 | -3.985 | -1.782 | 0.05751 |
| 5 | 6.076 | -0.009896 | -1.693000E-07 | 6.337000E-14 | -6.797000E-17 | 5.734000E-24 | -0.3009 | -6.78 | -1.595 | 5.333 |
| 6 | 2.433 | -0.1621 | -7.844000E-08 | 6.222000E-12 | -1.370000E-18 | -8.430000E-20 | 0.4076 | 0.3585 | 6.393 | 0.01144 |
| 7 | 6.076 | -0.009896 | -1.693000E-07 | 6.337000E-14 | -6.797000E-17 | 5.734000E-24 | -0.3009 | -6.78 | -1.595 | 5.333 |
| 8 | 0.9425 | 12.517 | -3.993000E-07 | -4.379000E-12 | -6.744000E-15 | -2.664000E-18 | -0.4249 | -3.985 | -1.782 | 0.05751 |
| 9 | -2.334 | 1.123e+09 | -2.558000E-08 | -2.959000E-13 | -4.342000E-15 | 8.358000E-24 | 5.621 | -12.283 | 0.938 | -18.734 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.017 | 5.807 | 0 | 0 | decenter first |
| 10 | 0 | -4.7104673 | 1.776 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 6.95108 | mm | 2.58 | printed | table, calculated from the places of the last two surfaces |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Traced: light that fills the pupil meets on the screen within 0.37 to 0.48 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
