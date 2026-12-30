# Eyepiece for a head-worn display with a prism and four reflections, 58.96 mm

- lens: US5909325A/example-9
- source: US5909325A
- example: Example 9, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 58.96
- half_field_deg: 18.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism in front of the eye. The light is
reflected four times inside it and the same faces are used more than once. The table runs
backwards, from the eye to the display. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and the angle theta, from the middle of the
  pupil, or as distances along the axis. The shifts, tilts and distances here were calculated from
  these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.5), (0, -11.5), (15, 0), (15, 11.5), (15,
  -11.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.631856 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -297.47001 | 5.3658158 | 1.5163 / 64.15 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -184.73185, x: -95.63311 | -22.3381726 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -391.71678, x: -70.59919 | 12.9973749 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -184.73185, x: -95.63311 | -20.1579542 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 1829.41197 | 36.7587432 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -184.73185, x: -95.63311 | 0.0873123 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -4.10836 | -3.1978 | -1.372100E-07 | -4.870140E-14 | 0 | 0 | -0.829115 | -0.00707304 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -4.10836 | -3.1978 | -1.372100E-07 | -4.870410E-14 | 0 | 0 | -0.829115 | -0.00707304 | 0 | 0 |
| 13 | -4.10836 | -3.1978 | -1.372100E-07 | -4.870410E-14 | 0 | 0 | -0.829115 | -0.00707304 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 29.41 | 0.23 | 0 | 0 | decenter first |
| 4 | 0 | -13.3595679 | -34.15 | 0 | 0 | decenter first |
| 6 | 0 | -27.0764608 | 17.79 | 0 | 0 | decenter first |
| 8 | 0 | 32.6067007 | -17.79 | 0 | 0 | decenter first |
| 10 | 0 | -76.3651725 | -12.95 | 0 | 0 | decenter first |
| 12 | 0 | 69.9054897 | 12.95 | 0 | 0 | decenter first |
| 14 | 0 | -64.2872926 | -20.39 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.060 mm (rms diameter).
- Focal length: the patent prints none for this example. 58.96 mm was traced with a ray close to
  the axial ray (in y it is 49.62 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
