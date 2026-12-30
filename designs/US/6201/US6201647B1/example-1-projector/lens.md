# Video helmet projector beside the axis, 30 x 36 degrees

- lens: US6201647B1/example-1-projector
- source: US6201647B1
- example: Example 1, table 2
- type: headset eyepiece
- elements: 5
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 22.8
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
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.2), (0, -16.2), (13.5, 0), (13.5, 16.2),
  (13.5, -16.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, sphere with the radius -36.091.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, pupil of the projector |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 60.161, x: 16.489 | 5 | 1.64 / 58.12 | surface 2 in the patent |
| 4 | sphere | 51.886 | 0.1 | air | surface 3 in the patent |
| 5 | anamorphic asphere | y: 7.777, x: 58.134 | 5 | 1.704 / 52.58 | surface 4 in the patent |
| 6 | sphere | 30.054 | 2.9 | air | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: 54.187, x: 128.182 | 14.46 | 1.75 / 50 | surface 6 in the patent |
| 9 | anamorphic asphere | y: -50.311, x: 0.016897 | 0.1 | air | surface 7 in the patent |
| 10 | sphere | 72.275 | 1 | 1.847 / 23.8 | surface 8 in the patent |
| 11 | sphere | 19.669 | 20.295 | 1.666 / 55.72 | surface 9 in the patent |
| 12 | anamorphic asphere | y: -30.394, x: -29.738 | 9.142 | air | surface 10 in the patent |
| 13 | sphere | -36.091 |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -5.007 | -6.774 | 1.439000E-05 | -8.091000E-09 | -6.594000E-12 | 6.299000E-15 | 0.2091 | 0.2388 | 0.1225 | 0.1934 |
| 5 | 0.1227 | -4.59 | 1.389000E-05 | -1.615000E-08 | 2.534000E-11 | -1.162000E-14 | -0.7779 | -0.5058 | 0.007286 | 0.04087 |
| 8 | -139.6 | -28.658 | 3.236000E-05 | -3.124000E-08 | 1.510000E-11 | 1.994000E-15 | 0.003902 | 0.04664 | 0.03435 | 0.0992 |
| 9 | -4.261e+07 | -4.261e+07 | 1.830000E-05 | -4.299000E-08 | 5.337000E-11 | -2.492000E-14 | -0.1803 | 0.03497 | 0.05517 | 0.02056 |
| 12 | -28.118 | -45.633 | -3.973000E-05 | 6.667000E-08 | 2.590000E-10 | -3.704000E-13 | 0.02176 | 0.26 | 0.004092 | 0.1711 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 11.995 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 1.005 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 9.142 | mm | 2.57 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Traced: light that fills the pupil meets on the screen within 0.11 to 0.32 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
