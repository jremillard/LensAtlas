# Headset optics with a wide field, curved mirror, wedge lens and relay of five lenses

- lens: US5793339A/example-10
- source: US5793339A
- example: Example 10, in text.md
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
| 1 | sphere | infinity | 53.1 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -73.606, x: -57.661 | -47.818 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -13.519, x: -32.574 | -16.983465 | 1.49913 / 66.9 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -24.789, x: -48.321 | -22.3346956 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -77.812 | -13.018 | 1.6583 / 53.4 | surface 5 in the patent |
| 10 | sphere | 46.896 | -7.184 | air | surface 6 in the patent |
| 11 | sphere | -43.477 | -13.915 | 1.60691 / 61 | surface 7 in the patent |
| 12 | sphere | 14.861 | -1.711 | 1.755 / 27.6 | surface 8 in the patent |
| 13 | sphere | 78.04 | -1.714 | air | surface 9 in the patent |
| 14 | sphere | -57.351 | -6.712 | 1.52154 / 66.5 | surface 10 in the patent |
| 15 | sphere | 48.03 | -0.5 | air | surface 11 in the patent |
| 16 | sphere | -26.135 | -8.719 | 1.64277 / 56.1 | surface 12 in the patent |
| 17 | sphere | 738.733 | -8.719 | air | surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.170305 | 0.015884 | 2.097730E-07 | -1.230450E-11 | 0 | 0 | -0.712283 | -1.87849 | 0 | 0 |
| 5 | -1.69903 | -1.76249 | -3.398160E-06 | 3.505940E-14 | 0 | 0 | -1.92936 | 18.7523 | 0 | 0 |
| 7 | 9.04295 | -0.416644 | -1.671850E-05 | -2.231810E-09 | 0 | 0 | -0.350362 | 1.21427 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.26 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 2.32 | -52.275 | 0 | 0 | decenter first |
| 6 | 0 | -18.5493236 | 25.252 | 0 | 0 | decenter first |
| 8 | 0 | 1.4938158 | -1.226 | 0 | 0 | decenter first |
| 18 | 0 | -3.484 | -19.864 | 0 | 0 | decenter first |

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
  meet within 0.03 to 0.10 mm (rms diameter), with the full 10 mm within 0.07 to 0.30 mm.
- The table is the one for 0 diopters. The patent also prints how parts move for -3, -6 and +2
  diopters. That was not read.
- The decimal point of the radius of surface 7 is missing in the text (-43477). It is -43.477,
  close to the other examples.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
