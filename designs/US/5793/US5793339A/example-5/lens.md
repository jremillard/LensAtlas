# Headset optics with a wide field, curved mirror, wedge lens and relay of five lenses

- lens: US5793339A/example-5
- source: US5793339A
- example: Example 5, in text.md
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
| 1 | sphere | infinity | 53.085 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -73.261, x: -57.4666 | -48.426 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -13.488, x: -34.244 | -15.7908341 | 1.487 / 70.4 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -24.745, x: -48.961 | -22.323654 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -75.875 | -13.313 | 1.65506 / 54.2 | surface 5 in the patent |
| 10 | sphere | 47.757 | -6.63 | air | surface 6 in the patent |
| 11 | sphere | -43.357 | -14.18 | 1.6073 / 61 | surface 7 in the patent |
| 12 | sphere | 14.881 | -1.768 | 1.755 / 27.6 | surface 8 in the patent |
| 13 | sphere | 77.898 | -1.922 | air | surface 9 in the patent |
| 14 | sphere | -60.167 | -6.74 | 1.52422 / 66.7 | surface 10 in the patent |
| 15 | sphere | 45.128 | -0.5 | air | surface 11 in the patent |
| 16 | sphere | -26.477 | -8.783 | 1.64862 / 55.2 | surface 12 in the patent |
| 17 | sphere | 542.733 | -8.575 | air | surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.158972 | 0.042534 | 1.949990E-07 | -1.214010E-11 | 0 | 0 | -0.716898 | -1.87289 | 0 | 0 |
| 5 | -1.761358 | -1.881629 | -3.304560E-06 | 3.059230E-14 | 0 | 0 | -1.90466 | 18.9389 | 0 | 0 |
| 7 | 8.516905 | -0.433533 | -1.887930E-05 | -2.542360E-09 | 0 | 0 | -0.36487 | 1.26182 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.02 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 1.312 | -51.6 | 0 | 0 | decenter first |
| 6 | 0 | -18.6200885 | 24.589 | 0 | 0 | decenter first |
| 8 | 0 | 1.511411 | -1.53 | 0 | 0 | decenter first |
| 18 | 0 | -3.299 | -20.069 | 0 | 0 | decenter first |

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
  meet within 0.04 to 0.11 mm (rms diameter), with the full 10 mm within 0.09 to 0.36 mm.
- The text lost the name of a number of surface 4: 8.516905 behind K_y is K_x. In examples 6 to 12
  K_x stands there with about the same value.
- The table is the one for 0 diopters. The patent also prints how parts move for -3, -6 and +2
  diopters. That was not read.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
