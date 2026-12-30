# Eyepiece for a head-worn display with a folded prism, 53.4 mm, 30 x 22.7 degrees

- lens: US6014261A/example-15
- source: US6014261A
- example: Example 15, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 53.4
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A block of glass or plastic with tilted faces and mirrors in front of the eye, and a small display
above it. By Olympus, from the patent "Optical system and optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z and tilt. As the text of the
  example says, they count from surface 2 and its tilted axis; only the image plane is given from
  the pupil and its axis. The shifts, tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 33.963 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -161.077 | 6.808 | 1.744 / 44.7 | surface 2 in the patent |
| 4 | sphere | -19.73 | 9 | 1.7356 / 38.6 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -132.032, x: -79.749 | -21.7585922 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -323.588, x: -87.689 | 3.8674961 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -35.593 | 1.569 | 1.6206 / 36.28 | surface 6 in the patent |
| 11 | sphere | 146.141 | 12.5771811 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -0.597576 | -3.401113 | -4.353420E-07 | 1.376750E-14 | 0 | 0 | 0.00154099 | 9.89904 | 0 | 0 |
| 8 | 0 | 0 | -1.198820E-06 | -6.523870E-10 | 0 | 0 | -0.358157 | -0.394845 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.398 | 14.96 | 0 | 0 | decenter first |
| 5 | 0 | 9.652 | -46.62 | 0 | 0 | decenter first |
| 7 | 0 | -8.1788928 | 11.92 | 0 | 0 | decenter first |
| 9 | 0 | -29.5467523 | 69.12 | 0 | 0 | decenter first |
| 12 | 0 | 16.604125 | -42.93 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.032 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.021 mm (rms diameter).
- Focal length: the patent prints none for this example. 53.4 mm was traced with a ray close to
  the axial ray (in y it is 49.65 mm).
- A face that is used more than once has a row for each pass.
- The text gives surface 6 no distance, the table prints Z = 20.000. Counted from surface 3, along
  the axis of surface 2, the picture is sharp and in the middle of the display; so 6.808 mm + 20
  mm behind surface 2 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
