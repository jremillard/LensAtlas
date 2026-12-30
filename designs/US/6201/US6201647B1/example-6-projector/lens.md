# Video helmet projector beside the axis, 34 x 24 degrees

- lens: US6201647B1/example-6-projector
- source: US6201647B1
- example: Example 6, table 12
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 20.4
- wavelength_um: 0.58756
- reading: AI

## Description

The projector of a video helmet by Minolta. It scans or throws a picture onto a small curved
screen, partly through the same lens through which the eye looks at that screen. The pupil lies
beside the axis. Some faces have different shapes along and across.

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
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.8), (0, -10.8), (15.3, 0), (15.3, 10.8),
  (15.3, -10.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, sphere with the radius 109.211.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10.456 | air | stop, pupil of the projector |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 109.078, x: 54.596 | 6.933 | 1.719 / 51.83 | surface 2 in the patent |
| 4 | anamorphic asphere | y: -40.708, x: -67.301 | 2.2684188 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 73.42 | 3.404 | 1.654 / 32.37 | surface 4 in the patent |
| 7 | sphere | 26.498 | 57.0378399 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: 311.948, x: 103.357 | 13 | 1.487 / 70.4 | surface 6 in the patent |
| 10 | anamorphic asphere | y: 1554000, x: -322.8206 | 7.391 | air | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 109.211 |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2.05 | 1.882 | -2.470000E-07 | -7.414000E-09 | -2.540000E-11 | 8.772000E-13 | -0.05608 | 1.119 | 2.117 | -1.297 |
| 4 | -0.9957 | 4.987 | 4.596000E-08 | -1.552000E-10 | 6.478000E-14 | 3.089000E-13 | 5.723 | 7.018 | -8.074 | 0.4965 |
| 9 | 0.9425 | 12.517 | 3.993000E-07 | 4.379000E-12 | 6.744000E-15 | 2.664000E-18 | -0.4249 | -3.985 | -1.782 | 0.05751 |
| 10 | -2.334 | 1.123e+09 | -2.558000E-08 | -2.959000E-13 | -4.342000E-15 | 8.358000E-24 | 5.621 | -12.283 | 0.938 | -18.734 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.567 | -2.091 | 0 | 0 | decenter first |
| 5 | 0 | -1.1705091 | 3.476 | 0 | 0 | decenter first |
| 8 | 0 | -4.8895216 | 11.615 | 0 | 0 | decenter first |
| 11 | 0 | 3.985 | 1.78 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 7.391 | mm | 2.54 | printed | table, calculated from the places of the last two surfaces |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The term AR of surface 6 is printed as 0.3993 x 10^6; the sister table 11 shows that a minus
  sign is lost: 0.3993 x 10^-6.
- Traced: light that fills the pupil meets on the screen within 0.04 to 0.40 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
