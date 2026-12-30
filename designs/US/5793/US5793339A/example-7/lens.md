# Headset optics with a wide field, curved mirror, wedge lens and relay of five lenses

- lens: US5793339A/example-7
- source: US5793339A
- example: Example 7, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

Optics for a display worn on the head, by Olympus, from the patent "Visual display apparatus". A
tilted curved mirror in front of the eye makes a picture in the air. A wedge-shaped lens with two
tilted aspheric surfaces and a relay of five lenses throw it onto a small display beside the eye.
The field of one eye is 85 degrees wide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives Y and Z of each surface from the middle of the pupil and an angle in the plane
  of the drawing, positive from +z towards +y. The relay lenses share one axis, along which their
  distances are measured. The display is shifted and tilted against that axis. The shifts, tilts
  and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, -30), (0, -60), (0, 25), (33.75, 0), (33.75,
  -30), (33.75, -60), (33.75, 25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 52.11 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -73.386, x: -57.821 | -48.354 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -13.448, x: -33.307 | -16.4040352 | 1.49557 / 68.1 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -24.579, x: -48.534 | -22.3979259 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -74.068 | -12.78 | 1.6583 / 53.4 | surface 5 in the patent |
| 10 | sphere | 48.464 | -6.953 | air | surface 6 in the patent |
| 11 | sphere | -43.58 | -14.638 | 1.60673 / 61 | surface 7 in the patent |
| 12 | sphere | 14.806 | -1.09 | 1.755 / 27.6 | surface 8 in the patent |
| 13 | sphere | 77.638 | -1.93 | air | surface 9 in the patent |
| 14 | sphere | -57.886 | -6.84 | 1.52095 / 67 | surface 10 in the patent |
| 15 | sphere | 47.786 | -0.5 | air | surface 11 in the patent |
| 16 | sphere | -26.205 | -8.79 | 1.64407 / 55.9 | surface 12 in the patent |
| 17 | sphere | 633.324 | -8.587 | air | surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.187077 | -0.013413 | 2.117150E-07 | -1.237060E-11 | 0 | 0 | -0.699451 | -1.87248 | 0 | 0 |
| 5 | -1.78282 | -1.812411 | -3.333420E-06 | 1.721710E-11 | 0 | 0 | -1.88807 | 0.00245019 | 0 | 0 |
| 7 | 8.753754 | -0.454147 | -1.738020E-05 | -2.215620E-09 | 0 | 0 | -0.363497 | 1.21388 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -30.399 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0.624 | -51.842 | 0 | 0 | decenter first |
| 6 | 0 | -18.5460449 | 24.831 | 0 | 0 | decenter first |
| 8 | 0 | 1.3348872 | -1.13 | 0 | 0 | decenter first |
| 18 | 0 | -3.335 | -20.331 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.47 | printed | place of the display in the table |

## Printed but not compared

- Values of the conditions (1) to (3). They follow from the radii and tilts.
- Spot diagrams: only as figures.

## Notes

- Direction of the light: the table runs from the eye to the display, against the real direction.
- Field: the patent does not repeat the field for this example. It prints 25 degrees towards the
  nose, 60 degrees towards the temple and 33.75 degrees up and down for examples 1 to 4. The same
  is used here.
- Check: rays were traced from the eye to the display for all fields. With a pupil of 4 mm they
  meet within 0.03 to 0.10 mm (rms diameter), with the full 10 mm within 0.10 to 0.30 mm.
- Misprint: the patent prints B_R = -0.221562E-10 for surface 4. The other examples have about
  -0.25E-08 there, and with -0.221562E-08 the spots at a pupil of 8 mm are a third smaller. So
  -0.221562E-08 is used.
- The ray straight ahead meets the display 0.42 mm from its middle. Nothing was changed for that:
  all fields are sharp with the numbers here. A shift of the display by -3.75 mm instead of -3.335
  would bring it to the middle.
- The table is the one for 0 diopters. The patent also prints how parts move for -3, -6 and +2
  diopters. That was not read.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
