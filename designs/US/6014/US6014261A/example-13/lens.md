# Eyepiece for a head-worn display with a folded prism, 48.0 mm, 30 x 22.7 degrees

- lens: US6014261A/example-13
- source: US6014261A
- example: Example 13, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 48.03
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
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -203.051 | 18 | 1.662 / 53.23 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -93.83, x: -77.751 | -24.9093028 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -85.607, x: -56.92 | -0.933598 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -33.119 | 1.682 | 1.755 / 27.6 | surface 5 in the patent |
| 10 | sphere | 927.298 | 7.234487 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.782108 | 1.005172 | -8.243960E-09 | 1.365750E-11 | 0 | 0 | 0.197482 | -0.0934513 | 0 | 0 |
| 7 | 0 | 0 | 3.150460E-07 | -3.701110E-11 | 0 | 0 | -2.22485 | 2.37352 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 12 | 0 | 0 | decenter first |
| 4 | 0 | 3.478 | -33 | 0 | 0 | decenter first |
| 6 | 0 | -3.471472 | 13 | 0 | 0 | decenter first |
| 8 | 0 | -23.0316703 | 70.28 | 0 | 0 | decenter first |
| 11 | 0 | 13.5926161 | -20.98 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.035 mm (rms diameter).
- Focal length: the patent prints none for this example. 48.03 mm was traced with a ray close to
  the axial ray (in y it is 49.11 mm).
- A face that is used more than once has a row for each pass.
- Misprints: three numbers have lost their minus sign: the tilt of surface 2 (printed 12.00), BR
  of surface 4 (printed 3.70111 x 10^-11) and the tilt of the image plane (printed 41.30). With
  all three signs the picture is sharp and in the middle of the display; without any of them it is
  not.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
