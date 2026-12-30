# Eyepiece for a head-worn display with a folded prism, 48.9 mm, 30 x 22.7 degrees

- lens: US6014261A/example-10
- source: US6014261A
- example: Example 10, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 48.94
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
- The patent gives the place of a surface as shift Y from the axis of the pupil, distance Z and
  tilt. Z counts from surface 2, as the text of the example says; only the Z of the image plane
  counts from the pupil. The shifts, tilts and distances here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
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
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -175.289 | 10.2958698 | 1.5941 / 44.13 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -426.084 | 7.4494223 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -75.87 | 3.0326807 | 1.6287 / 58.59 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -80.178, x: -63.594 | -3.3989571 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -75.87 | -9.3264488 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -426.084 | -4.7981612 | 1.5941 / 44.13 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | anamorphic asphere | y: -211.47, x: -55.393 | 1.1852569 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -32.943 | 5.6261164 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -155.22 | 8.043480E-07 | 9.277030E-10 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | -0.688484 | -0.869793 | -7.172510E-08 | -6.387270E-14 | 0 | 0 | -0.260622 | 3.85581 | 0 | 0 |
| 15 | 0 | 0 | 1.180930E-09 | 2.015420E-15 | 0 | 0 | -9.04087 | -14.0853 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -14.072 | -10 | 0 | 0 | decenter first |
| 4 | 0 | 3.2159992 | -15.38 | 0 | 0 | decenter first |
| 6 | 0 | 10.9664584 | -10.52 | 0 | 0 | decenter first |
| 8 | 0 | 5.231484 | -4.1 | 0 | 0 | decenter first |
| 10 | 0 | -5.0012666 | 4.1 | 0 | 0 | decenter first |
| 12 | 0 | -9.4220196 | 10.52 | 0 | 0 | decenter first |
| 14 | 0 | 10.9139468 | 15.903 | 0 | 0 | decenter first |
| 16 | 0 | -43.2301696 | 68.527 | 0 | 0 | decenter first |
| 18 | 0 | 8.1336425 | -29.42 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.035 to
  0.070 mm (rms diameter).
- Focal length: the patent prints none for this example. 48.94 mm was traced with a ray close to
  the axial ray (in y it is 50.64 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
