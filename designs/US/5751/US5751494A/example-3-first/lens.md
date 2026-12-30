# Helmet display prism by Olympus, half of a double picture, example 3, first prism

- lens: US5751494A/example-3-first
- source: US5751494A
- example: Example 3, first ocular optical system
- type: head-mounted display
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 27.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a helmet display by Olympus, from the patent "Image display apparatus". Two
displays, each with its own prism, stand in front of one eye. Their pictures join to one very wide
picture. This is the first of the two. The light enters a prism, is reflected by a hollow mirror
inside it, then by total reflection at the first face, and leaves to the display. The trace runs
backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each face as Y, Z and an angle, from the middle of the pupil of
  the eye. The shifts, tilts and distances here were calculated from these numbers. The printed
  angles count the other way round (counterclockwise).
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.26), (0, -17.26), (22.5, 0), (22.5, 17.26),
  (22.5, -17.26).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.049 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -87.719, x: -81.032 | -4.668 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -40.507, x: -53.091 | -8.382823 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -87.719, x: -81.032 | -1.123 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -68.761, x: 45.068 | 7.1241149 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.332520E-06 | 1.817400E-12 | 0 | 0 | -1.02997 | 5.73932 | 0 | 0 |
| 5 | 1.39035 | -1.51236 | -4.378760E-08 | -1.181640E-11 | 0 | 0 | 3.8014 | -3.58216 | 0 | 0 |
| 7 | 0 | 0 | -1.332520E-06 | 1.817400E-12 | 0 | 0 | -1.02997 | 5.73932 | 0 | 0 |
| 9 | 0 | 0 | 7.483680E-09 | -1.570380E-08 | 0 | 0 | -14.2627 | 1.000000E-10 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.934 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -14.022 | 52.97 | 0 | 0 | decenter first |
| 6 | 0 | 12.1710717 | -52.97 | 0 | 0 | decenter first |
| 8 | 0 | 32.99 | -59.79 | 0 | 0 | decenter first |
| 10 | 0 | -2.1018061 | -9.76 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | height of the middle ray of the field (0, 0) on the display | trace from the pupil | 0 | mm | 0.05 | printed | place of the display in the table, text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed field of each half is 45 x 34.52 degrees.
- The angles are measured from the straight view. The patent prints no focal length. The proof of
  the table is that the light of all listed fields meets on the display, and the middle of the
  picture on its middle.
- The spots on the display (RMS diameter, pupil 4 mm) are 0.03 to 0.23 mm. The display is about 25
  mm wide.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
