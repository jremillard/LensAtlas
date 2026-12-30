# Headset optics with a wide field, curved mirror, wedge lens and relay of six lenses

- lens: US5793339A/example-2
- source: US5793339A
- example: Example 2, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

Optics for a display worn on the head, by Olympus, from the patent "Visual display apparatus". A
tilted curved mirror in front of the eye makes a picture in the air. A wedge-shaped lens with two
tilted aspheric surfaces and a relay of six lenses throw it onto a small display beside the eye.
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
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53.193 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -73.925, x: -56.047 | -49.817 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -17.937, x: -39.743 | -16.9961302 | 1.62 / 60.3 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -22.713, x: -22.032 | -18.3213669 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -47.696 | -19.179 | 1.62189 / 59.9 | surface 5 in the patent |
| 10 | sphere | 37.907 | -8.797 | air | surface 6 in the patent |
| 11 | sphere | -41.178 | -7.459 | 1.57325 / 63 | surface 7 in the patent |
| 12 | sphere | 18.809 | -1 | 1.755 / 27.6 | surface 8 in the patent |
| 13 | sphere | 98.492 | -4.484 | air | surface 9 in the patent |
| 14 | sphere | -47.373 | -7.908 | 1.62 / 60.3 | surface 10 in the patent |
| 15 | sphere | 99.015 | -0.1 | air | surface 11 in the patent |
| 16 | sphere | -25.681 | -13.617 | 1.62 / 60.3 | surface 12 in the patent |
| 17 | sphere | 67.228 | -1 | 1.755 / 27.6 | surface 13 in the patent |
| 18 | sphere | -280.298 | -5.255 | air | surface 14 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.002027 | -0.121576 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1.2441 | -0.864551 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0.697794 | -0.467511 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.587 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 5.022 | -64.82 | 0 | 0 | decenter first |
| 6 | 0 | -13.7542177 | 17.12 | 0 | 0 | decenter first |
| 8 | 0 | 2.5884402 | 18.205 | 0 | 0 | decenter first |
| 19 | 0 | -3.444 | -15.88 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Values of the conditions (1) to (3). They follow from the radii and tilts.
- Spot diagrams: only as figures.

## Notes

- Direction of the light: the table runs from the eye to the display, against the real direction.
- Field: the patent prints 25 degrees towards the nose and 60 degrees towards the temple for one
  eye, and 33.75 degrees up and down. y is the horizontal direction here, x the vertical one. Both
  eyes together see 120 degrees.
- Check: rays were traced from the eye to the display for all fields. With a pupil of 4 mm they
  meet within 0.02 to 0.06 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
