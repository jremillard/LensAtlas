# Video helmet eyepiece beside the axis, 45 x 50 degrees

- lens: US6201647B1/example-1-eyepiece
- source: US6201647B1
- example: Example 1, table 1
- type: headset eyepiece
- elements: 4
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 32.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Minolta. The eye does not look along the axis of the lens but
beside it. That leaves room on the same side for a second set of lenses, which throws the picture
onto a small reflecting screen through the same lens. Some faces have different shapes along and
across.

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
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.5), (0, -22.5), (20.25, 0), (20.25, 22.5),
  (20.25, -22.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, sphere with the radius -36.091.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 35.126, x: 26.688 | 5 | 1.75 / 50 | surface 2 in the patent |
| 4 | sphere | 110.105 | 0.01 | air | surface 3 in the patent |
| 5 | anamorphic asphere | y: 54.187, x: 128.182 | 14.46 | 1.75 / 50 | surface 4 in the patent |
| 6 | anamorphic asphere | y: -50.311, x: 0.016897 | 0.1 | air | surface 5 in the patent |
| 7 | sphere | 72.275 | 1 | 1.847 / 23.8 | surface 6 in the patent |
| 8 | sphere | 19.669 | 20.295 | 1.666 / 55.72 | surface 7 in the patent |
| 9 | anamorphic asphere | y: -30.394, x: -29.738 | 9.142 | air | surface 8 in the patent |
| 10 | sphere | -36.091 |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.499 | -4.59 | 8.827000E-08 | -2.333000E-08 | 5.703000E-11 | -3.919000E-14 | -2.578 | 0.07136 | 0.01293 | -0.05008 |
| 5 | -139.6 | -28.658 | 3.236000E-05 | -3.124000E-08 | 1.510000E-11 | 1.994000E-15 | 0.003902 | 0.04664 | 0.03435 | 0.0992 |
| 6 | -4.261e+07 | -4.261e+07 | 1.830000E-05 | -4.299000E-08 | 5.337000E-11 | -2.492000E-14 | -0.1803 | 0.03497 | 0.05517 | 0.02056 |
| 9 | -28.118 | -45.633 | -3.973000E-05 | 6.667000E-08 | 2.597000E-10 | -3.704000E-13 | 0.02176 | 0.26 | 0.004092 | 0.1711 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -9 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of six directions is sharpest | see Fields | 9.142 | mm | 0.56 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Surface 5 has the radius of 0.016897 across and a conic constant of -4 x 10^7. Together they
  make a face that is nearly flat.
- Traced: light that fills the pupil meets on the screen within 0.02 to 0.46 mm (rms diameter) for
  the listed fields, 90 percent of the angle of view.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
