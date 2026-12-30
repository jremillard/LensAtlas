# Headset optics with a wide field, curved mirror, wedge lens and relay of five lenses

- lens: US5793339A/example-12
- source: US5793339A
- example: Example 12, in text.md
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
| 1 | sphere | infinity | 53.065 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -74.342, x: -56.047 | -46.774 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -13.925, x: -50.846 | -16.6478282 | 1.4879 / 70.4 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -26.418, x: -47.419 | -21.5928088 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -101.15 | -15.559 | 1.6583 / 53.4 | surface 5 in the patent |
| 10 | sphere | 41.905 | -5.749 | air | surface 6 in the patent |
| 11 | sphere | -41.227 | -12.741 | 1.60849 / 60.9 | surface 7 in the patent |
| 12 | sphere | 15.255 | -1 | 1.755 / 27.6 | surface 8 in the patent |
| 13 | sphere | 92.419 | -2.122 | air | surface 9 in the patent |
| 14 | sphere | -44.796 | -7.472 | 1.53638 / 65.7 | surface 10 in the patent |
| 15 | sphere | 58.162 | -0.5 | air | surface 11 in the patent |
| 16 | sphere | -25.005 | -8.807 | 1.6652 / 52.8 | surface 12 in the patent |
| 17 | sphere | 3628.295 | -7.748 | air | surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.074377 | 0.109508 | 1.527660E-07 | -8.168260E-12 | 0 | 0 | -0.768729 | -2.05126 | 0 | 0 |
| 5 | 1.515165 | -1.847003 | -3.144700E-06 | 1.241640E-11 | 0 | 0 | -1.99405 | 1.19458 | 0 | 0 |
| 7 | 9.710738 | -0.123396 | -1.833040E-05 | -3.810760E-09 | 0 | 0 | -0.254281 | 1.24106 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.26 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0.566 | -53.108 | 0 | 0 | decenter first |
| 6 | 0 | -16.5208233 | 22.411 | 0 | 0 | decenter first |
| 8 | 0 | 1.7410397 | 5.482 | 0 | 0 | decenter first |
| 18 | 0 | -4.891 | -20.999 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Values of the conditions (1) to (3). They follow from the radii and tilts.
- Spot diagrams: only as figures.

## Notes

- Direction of the light: the table runs from the eye to the display, against the real direction.
- Field: the patent does not repeat the field for this example. It prints 25 degrees towards the
  nose, 60 degrees towards the temple and 33.75 degrees up and down for examples 1 to 4. The same
  is used here.
- Check: rays were traced from the eye to the display for all fields. With a pupil of 4 mm they
  meet within 0.03 to 0.10 mm (rms diameter), with the full 10 mm within 0.09 to 0.36 mm.
- Misprints: five numbers were changed after tracing. A minus sign is missing in the print at Y =
  63.452 of surface 5, at the radius 44.796 of surface 10 and in the exponent of B_R = 0.124164E10
  of surface 3; the other examples have it. The angle of surface 3 is printed as 58.108 and Y of
  surface 4 as -58.926. With 53.108 and -53.926 the picture is sharp and the ray straight ahead
  meets the display 0.01 mm from its middle.
- K_x of surface 3 is 1.515165 as printed. In examples 5 to 8 it is about -1.8 to -2.1. The sign
  hardly matters for the picture, so it was left.
- The table is the one for 0 diopters. The patent also prints how parts move for -3, -6 and +2
  diopters. That was not read.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
