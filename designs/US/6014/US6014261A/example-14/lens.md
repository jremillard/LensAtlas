# Eyepiece for a head-worn display with a folded prism, 49.8 mm, 35 x 26.6 degrees

- lens: US6014261A/example-14
- source: US6014261A
- example: Example 14, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 49.82
- half_field_deg: 21.5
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
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 204.694 | 12.4525659 | 1.62 / 60.3 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -159.563, x: -100.471 | -20.6874386 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -630.426, x: -146.568 | 0.0171769 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -90 | 2.9252694 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -89.721 | 1.699 | 1.755 / 27.6 | surface 6 in the patent |
| 12 | sphere | 83.786 | 11.0539013 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -2.676128 | -2.036793 | -7.186840E-10 | -1.408190E-11 | 0 | 0 | 11.2006 | 1.7909 | 0 | 0 |
| 7 | 0 | 0 | 1.875260E-09 | -2.766680E-12 | 0 | 0 | 0.0211611 | 4.44627 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.185 | 15 | 0 | 0 | decenter first |
| 4 | 0 | 8.8971233 | -41.98 | 0 | 0 | decenter first |
| 6 | 0 | -9.4668605 | 14.2 | 0 | 0 | decenter first |
| 8 | 0 | -22.974967 | 56.68 | 0 | 0 | decenter first |
| 10 | 0 | 2.0697867 | -0.89 | 0 | 0 | decenter first |
| 13 | 0 | 13.8356208 | -30.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.044 mm (rms diameter).
- Focal length: the patent prints none for this example. 49.82 mm was traced with a ray close to
  the axial ray (in y it is 45.46 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
