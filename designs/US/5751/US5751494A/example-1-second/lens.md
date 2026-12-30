# Helmet display prism by Olympus, half of a double picture, example 1, second prism

- lens: US5751494A/example-1-second
- source: US5751494A
- example: Example 1, second ocular optical system
- type: head-mounted display
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 41.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a helmet display by Olympus, from the patent "Image display apparatus". Two
displays, each with its own prism, stand in front of one eye. Their pictures join to one very wide
picture. This is the second of the two. The light first passes through the prism of the other
display. Then it enters its own prism, is reflected by a hollow mirror, then at the entry face,
and leaves to the display. The trace runs backwards, from the eye to the display.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.5), (0, -22.5), (0, -37.5), (23.35, 0),
  (23.35, 22.5), (23.35, -22.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.433 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -203.318, x: -63.325 | -6.9801356 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -46.766, x: -44.155 | -4.5140312 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -138.155, x: -98.368 | 2.2758806 | 1.4922 / 57.5 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -67.244, x: -63.153 | -19.1732277 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -138.155, x: -98.368 | 0.4478766 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 106.761 | 4.4886403 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.61808 | 14.0694 | 6.022110E-09 | 6.006540E-15 | 0 | 0 | 7.86276 | -21.9167 | 0 | 0 |
| 5 | -0.544728 | -1.36362 | 7.312670E-10 | -3.482540E-10 | 0 | 0 | -6.43072 | 0.012566 | 0 | 0 |
| 7 | 0 | 0 | 1.648360E-06 | -3.289740E-10 | 0 | 0 | -0.33785 | -0.375061 | 0 | 0 |
| 9 | -0.57847 | 0.108357 | 4.218590E-07 | -7.895930E-11 | 0 | 0 | 0.284933 | -0.0242407 | 0 | 0 |
| 11 | 0 | 0 | 1.648360E-06 | -3.289740E-10 | 0 | 0 | -0.33785 | -0.375061 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15 | -5.06 | 0 | 0 | decenter first |
| 4 | 0 | -6.9494425 | 53.57 | 0 | 0 | decenter first |
| 6 | 0 | 23.2361006 | -29.61 | 0 | 0 | decenter first |
| 8 | 0 | 23.3479962 | -49.25 | 0 | 0 | decenter first |
| 10 | 0 | -13.5165048 | 49.25 | 0 | 0 | decenter first |
| 12 | 0 | -21.3996811 | 48.37 | 0 | 0 | decenter first |
| 14 | 0 | 9.9330825 | 4.67 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | height of the middle ray of the field (0, 0) on the display | trace from the pupil | 0 | mm | 0.05 | printed | place of the display in the table, text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Surface 3 is the reflecting face of the first prism. The light of the second display passes
  through it, so it must be half-transparent.
- The printed field of this half is 60 x 46.7 degrees: from -22.5 to 37.5 degrees in the plane of
  the drawing.
- The angles are measured from the straight view. The patent prints no focal length. The proof of
  the table is that the light of all listed fields meets on the display, and the middle of the
  picture on its middle.
- The spots on the display (RMS diameter, pupil 4 mm) are 0.07 to 0.38 mm. The display is about 25
  mm wide.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
