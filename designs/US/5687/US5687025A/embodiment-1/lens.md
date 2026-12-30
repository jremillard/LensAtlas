# Folded helmet display with an off-axis hollow mirror and a relay lens, embodiment 1

- lens: US5687025A/embodiment-1
- source: US5687025A
- example: Numerical value embodiment 1
- type: head-mounted display
- elements: 7
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A display for a helmet or for the head by Canon, from the patent "Image display apparatus and
image pickup apparatus". A relay lens makes a picture of the small display in the air, by way of a
tilted mirror. A large hollow mirror in front of the eye works as the magnifier. All mirrors are
used off their axes. That distorts the picture, and the faces with different curves in the two
directions and the tilted first relay lens put it right again. The table runs backwards, from the
eye to the display. The same system can take pictures, with a sensor in the place of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a distance, a shift in y and a tilt for each face, each counted from the face
  before. The tilt is counterclockwise and stays for all faces behind it.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 91.49 | air | stop, pupil of the eye, surface R0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -175.08, x: -108.521 | -65 | mirror | hollow mirror in front of the eye, surface 1 in the patent |
| 4 | sphere | infinity | 55 | mirror | flat mirror, surface 2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -185.663 | -70.17 | mirror | mirror of the relay system, surface 3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -28.812, x: -18.489 | -6 | 1.7725 / 49.6 | surface 4 in the patent |
| 9 | sphere | -60.144 | -3.81 | air | surface 5 in the patent |
| 10 | anamorphic asphere | y: -152.574, x: 46.267 | -2 | 1.76182 / 26.52 | surface 6 in the patent |
| 11 | sphere | -19.693 | -2.87 | air | surface 7 in the patent |
| 12 | sphere | -37.357 | -6 | 1.83481 / 42.72 | surface 8 in the patent |
| 13 | sphere | 167.323 | -0.1 | air | surface 9 in the patent |
| 14 | sphere | -22.281 | -6 | 1.51633 / 64.15 | surface 10 in the patent |
| 15 | sphere | -214.187 | -27.22 | air | surface 11 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.2128 | 0.73595 | -1.850700E-08 | 9.068700E-13 | -2.274400E-17 | 2.127600E-22 | 0.93838 | -0.18642 | 0.51033 | 2.169 |
| 8 | 0.97342 | 1.85712 | -2.162600E-06 | 1.390400E-09 | 0 | 0 | 0.63396 | 4.379 | 0 | 0 |
| 10 | -50.4476 | 285.845 | 3.235700E-05 | 1.366100E-07 | 0 | 0 | -0.68959 | -0.31621 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -50 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 11.15 | 0 | 0 | decenter first |
| 7 | 0 | -40.31 | -9.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | distance of the picture point from the middle in x | field (15, 0), middle ray, absolute value | 7.12 | mm | 0.17 | printed | width of the display 14.24 mm |
| y_height | height of the picture between the middle rays of the fields (0, 11.35) and (0, -11.35) |  | 10.8 | mm | 0.15 | printed | height of the display 10.8 mm |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Object: the eye sees the picture at -1 dioptre (printed), so the light converges at the pupil
  towards a point 1 m ahead.
- The spots on the display (RMS diameter, pupil 4 mm) are 0.04 to 0.14 mm.
- The middle ray meets the display at y = 1.52 mm. The patent does not say how far the middle of
  the display is moved from the axis of the relay lens. The picture is -10.79 mm high and 14.24 mm
  wide, as printed.
- The aperture is not printed. A pupil of 4 mm was used for the trace.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
