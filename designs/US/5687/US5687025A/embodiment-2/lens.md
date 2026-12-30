# Folded helmet display with an off-axis hollow mirror and a relay lens, embodiment 2

- lens: US5687025A/embodiment-2
- source: US5687025A
- example: Numerical value embodiment 2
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
| 3 | anamorphic asphere | y: -181.396, x: -123.263 | -60 | mirror | hollow mirror in front of the eye, surface 1 in the patent |
| 4 | sphere | infinity | 60 | mirror | flat mirror, surface 2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -222.744, x: -171.958 | -70 | mirror | mirror of the relay system, surface 3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -19.386 | -6 | 1.7725 / 49.6 | surface 4 in the patent |
| 9 | sphere | -34.617 | -3.4 | air | surface 5 in the patent |
| 10 | sphere | 25.127 | -2 | 1.76182 / 26.52 | surface 6 in the patent |
| 11 | sphere | -25.405 | -3.2 | air | surface 7 in the patent |
| 12 | sphere | 88.294 | -6 | 1.51633 / 64.15 | surface 8 in the patent |
| 13 | sphere | 20.868 | -0.2 | air | surface 9 in the patent |
| 14 | sphere | -51.65 | -6 | 1.7725 / 49.6 | surface 10 in the patent |
| 15 | sphere | 36.149 | -38.13 | air | surface 11 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.31594 | 1.50417 | -1.223400E-08 | -2.835500E-11 | 4.210500E-17 | -2.594100E-23 | -2.9784 | -1.2988 | 1.2112 | 3.8456 |
| 6 | 17.1395 | -12.5111 | -1.900100E-10 | -7.096900E-14 | 2.640200E-17 | -1.988200E-20 | 35.369 | -10.352 | 0.88926 | 1.5779 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -50 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 4 | 0 | 0 | decenter first |
| 7 | 0 | -50 | -17 | 0 | 0 | decenter first |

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
- The spots on the display (RMS diameter, pupil 4 mm) are 0.02 to 0.18 mm for all fields but the
  last one, which has 1.52 mm.
- The middle ray meets the display at y = 0.23 mm. The patent does not say how far the middle of
  the display is moved from the axis of the relay lens. The picture is -10.86 mm high and 13.94 mm
  wide, as printed.
- The aperture is not printed. A pupil of 4 mm was used for the trace.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
