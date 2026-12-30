# Helmet display prism by Olympus, half of a double picture, example 2, first prism

- lens: US5751494A/example-2-first
- source: US5751494A
- example: Example 2, first ocular optical system
- type: head-mounted display
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 34.6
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.45), (0, -13.45), (0, 30), (20.69, 0),
  (20.69, 13.45), (20.69, -13.45).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.384 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -275.138, x: -60.09 | -8.037 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -51.403, x: -44.032 | -4.1574793 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -275.138, x: -60.09 | 2.199 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: 47.332, x: 88.501 | 5.3447735 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.44555 | 15.022 | 9.178840E-09 | 1.390200E-13 | 0 | 0 | 5.57985 | -10.5788 | 0 | 0 |
| 5 | -0.675239 | -1.60227 | -1.269820E-09 | -2.398420E-10 | 0 | 0 | 6.1296 | -0.0343498 | 0 | 0 |
| 7 | -1.44555 | 15.022 | 9.178840E-09 | 1.390200E-13 | 0 | 0 | 5.57985 | -10.5788 | 0 | 0 |
| 9 | 1.09993 | 7.81962 | -3.844080E-05 | -4.127880E-10 | 0 | 0 | 0.590748 | -1.31359 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -14.777 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -11.239 | 53.08 | 0 | 0 | decenter first |
| 6 | 0 | 13.1766405 | -53.08 | 0 | 0 | decenter first |
| 8 | 0 | 40.158 | -61.16 | 0 | 0 | decenter first |
| 10 | 0 | -5.0456818 | 18.33 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | height of the middle ray of the field (0, 0) on the display | trace from the pupil | 0 | mm | 0.05 | printed | place of the display in the table, text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed field of this half is 53.45 x 41.38 degrees: from -13.45 to 40 degrees in the plane
  of the drawing. Light above 30 degrees misses a face in the trace, so the list of fields ends
  there.
- The angles are measured from the straight view. The patent prints no focal length. The proof of
  the table is that the light of all listed fields meets on the display, and the middle of the
  picture on its middle.
- The spots on the display (RMS diameter, pupil 4 mm) are 0.02 to 0.16 mm. The display is about 25
  mm wide.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
