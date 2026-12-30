# Eyepiece for a head-worn display with a folded prism, 45.1 mm, 30 x 22.7 degrees

- lens: US5748378A/example-3
- source: US5748378A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 45.1
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. By Olympus, from the
patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z and tilt, counted from the point
  where surface 2 meets the axis of the pupil. That point is behind the pupil by the first
  distance of the table. Only the display is counted from the pupil itself. The shifts, tilts and
  distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.48 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -736.361, x: -505.846 | -6.4971245 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -553.259 | -68.9374742 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 146.168, x: 128.931 | 19.1959095 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -736.361, x: -505.846 | -6.4971245 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -553.259 | 5.8314062 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -3.066970E-08 | 8.096870E-11 | 0 | 0 | 2.6398 | 0.0574278 | 0 | 0 |
| 7 | -0.407545 | -0.06771 | 5.505240E-09 | -1.514330E-12 | 0 | 0 | -1.55988 | 0.43769 | 0 | 0 |
| 9 | 0 | 0 | -3.066970E-08 | 8.096870E-11 | 0 | 0 | 2.6398 | 0.0574278 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -21.744 | 2.45 | 0 | 0 | decenter first |
| 4 | 0 | 44.9893884 | -55.717 | 0 | 0 | decenter first |
| 6 | 0 | -18.4477395 | -40.104 | 0 | 0 | decenter first |
| 8 | 0 | -32.1984532 | 95.821 | 0 | 0 | decenter first |
| 10 | 0 | 44.9893884 | -55.717 | 0 | 0 | decenter first |
| 12 | 0 | -19.591589 | -5.161 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- AP of surface 4 of the patent is printed as -0.155988 x 10^-1. The sister patent US5774268A
  prints -0.155988 x 10^1 for the same lens (its example 6). With that value the light spots are
  about five times smaller and the ray straight ahead meets the middle of the display within 0.001
  mm (0.36 mm beside it before). So -1.55988 is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.018 to
  0.034 mm (rms diameter).
- Focal length: the patent prints none for this example. 45.1 mm was traced with a ray close to
  the axial ray (in y it is 53.33 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
