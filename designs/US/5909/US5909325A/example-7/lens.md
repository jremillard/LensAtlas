# Eyepiece for a head-worn display with a prism and four reflections, 45.99 mm

- lens: US5909325A/example-7
- source: US5909325A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 45.99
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
| 1 | sphere | infinity | 26.241096 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 167.29667 | 24.2094602 | 1.5163 / 64.15 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: 400, x: 177.85569 | -29.0376379 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 200, x: 135.53337 | 33.4793179 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: 400, x: 177.85569 | -29.0376379 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 200, x: 135.53337 | 33.4793179 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: 400, x: 177.85569 | 19.1709449 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 92.5183 | -73.4978 | 1.772420E-07 | -5.684860E-11 | 0 | 0 | 2.37897 | 1.10409 | 0 | 0 |
| 7 | 14.6846 | -1.97114 | 1.506000E-08 | -1.635950E-11 | 0 | 0 | 2.72666 | -0.309412 | 0 | 0 |
| 9 | 92.5183 | -73.4978 | 1.772420E-07 | -5.684860E-11 | 0 | 0 | 2.37897 | 1.10409 | 0 | 0 |
| 11 | 14.6846 | -1.97114 | 1.506000E-08 | -1.635950E-11 | 0 | 0 | 2.72666 | -0.309412 | 0 | 0 |
| 13 | 92.5183 | -73.4978 | 1.772420E-07 | -5.684860E-11 | 0 | 0 | 2.37897 | 1.10409 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 25 | 18 | 0 | 0 | decenter first |
| 4 | 0 | -24.4894651 | -56.27 | 0 | 0 | decenter first |
| 6 | 0 | 38.8242957 | 6.88 | 0 | 0 | decenter first |
| 8 | 0 | -35.0663032 | -6.88 | 0 | 0 | decenter first |
| 10 | 0 | 38.8242957 | 6.88 | 0 | 0 | decenter first |
| 12 | 0 | -35.0663032 | -6.88 | 0 | 0 | decenter first |
| 14 | 0 | -15.5430626 | -11.12 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.026 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints AR of surface 5 as 0.177242 x 10^6. Surfaces 3, 5 and 7 are the same face and
  the two others have 0.177242 x 10^-6, so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.024 to
  0.059 mm (rms diameter).
- Focal length: the patent prints none for this example. 45.99 mm was traced with a ray close to
  the axial ray (in y it is 54.69 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
