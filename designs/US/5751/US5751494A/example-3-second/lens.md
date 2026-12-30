# Helmet display prism by Olympus, half of a double picture, example 3, second prism

- lens: US5751494A/example-3-second
- source: US5751494A
- example: Example 3, second ocular optical system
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
picture. This is the second of the two. The light enters a prism, is reflected by a hollow mirror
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.26), (0, -14), (22.5, 0), (22.5, 17.26),
  (22.5, -14).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.601 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -60.023, x: -57.132 | -34.8295085 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -61.296 | -46.5758255 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -60.023, x: -57.132 | 2.8108069 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 121.553 | 5.1895577 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.520980E-06 | 3.442600E-11 | 0 | 0 | 0.151248 | -2.17446 | 0 | 0 |
| 7 | 0 | 0 | 1.520980E-06 | 3.442600E-11 | 0 | 0 | 0.151248 | -2.17446 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -11.97 | 48.68 | 0 | 0 | decenter first |
| 4 | 0 | 43.6687007 | -95.07 | 0 | 0 | decenter first |
| 6 | 0 | -30.8341136 | 95.07 | 0 | 0 | decenter first |
| 8 | 0 | -6.9063135 | 51.02 | 0 | 0 | decenter first |
| 10 | 0 | 9.1319404 | 3.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | height of the middle ray of the field (0, 0) on the display | trace from the pupil | 0 | mm | 0.05 | printed | place of the display in the table, text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The tilt of the display is printed +103.64 degrees. The last lens face has -99.70 degrees, and
  with -103.64 the whole picture is sharp (0.1 mm instead of 0.4 to 0.6 mm), so the minus sign was
  lost.
- The printed field of each half is 45 x 34.52 degrees. On one side light beyond 14 degrees misses
  a face in the trace, so the list of fields ends there.
- The angles are measured from the straight view. The patent prints no focal length. The proof of
  the table is that the light of all listed fields meets on the display, and the middle of the
  picture on its middle.
- The spots on the display (RMS diameter, pupil 4 mm) are 0.10 to 0.14 mm. The display is about 25
  mm wide.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
