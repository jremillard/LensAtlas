# Eyepiece for a head-worn display with a folded prism, 49.6 mm, 30 x 22.7 degrees

- lens: US6014261A/example-6
- source: US6014261A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 49.55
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
  example says, surface 4 is given from surface 2 and its tilted axis, and surfaces 5 to 7 from
  surface 4 and its tilted axis; the image plane is given from the pupil. The shifts, tilts and
  distances here were calculated from these numbers.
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
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 39.024 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -480.18 | 1.627 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | sphere | 94.723 | 1.99 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 77.191 | 11.291 | 1.6554 / 54.18 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -118.749, x: -86.271 | -23.2700689 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | anamorphic asphere | y: -149.417, x: -81.023 | -5.0495878 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 416.536 | 10.2634935 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | -3.682175 | -8.00636 | -5.672830E-07 | 4.778720E-11 | 0 | 0 | -0.0390653 | -0.229718 | 0 | 0 |
| 10 | 0 | 0 | -1.114510E-07 | -4.011750E-10 | 0 | 0 | -0.409334 | -0.0471411 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.087 | 5.57 | 0 | 0 | decenter first |
| 5 | 0 | -2.109 | -1.81 | 0 | 0 | decenter first |
| 7 | 0 | 10 | -39.42 | 0 | 0 | decenter first |
| 9 | 0 | -15.0321314 | 19.42 | 0 | 0 | decenter first |
| 11 | 0 | -28.3698506 | 74.22 | 0 | 0 | decenter first |
| 13 | 0 | 22.3502741 | -31.39 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.014 mm (rms diameter).
- Focal length: the patent prints none for this example. 49.55 mm was traced with a ray close to
  the axial ray (in y it is 51.52 mm).
- A face that is used more than once has a row for each pass.
- Misprint: the patent prints 111.291 for Z of surface 5, a face 1.5 cm deep in the block. 11.291
  is used.
- Misprint: the patent prints AR = 5.67283 x 10^-7 for surface 5 without a minus sign. With it the
  picture is not sharp. With the minus sign, as in Example 5, it is sharp and in the middle of the
  display.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
