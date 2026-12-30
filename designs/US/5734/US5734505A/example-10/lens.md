# Eyepiece of a head-mounted display, two tilted half mirrors, field 40 degrees, example 10

- lens: US5734505A/example-10
- source: US5734505A
- example: Example 10, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 4
- half_field_deg: 20.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. Two tilted, curved half mirrors fold the
light twice between the eye and a small tilted display, which sits low or high in front of the
face. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distances along the line of sight, and for each surface its tilt against
  that line and its shift Y from it. The shifts, tilts and distances here were calculated from
  these numbers. A positive printed tilt turns the surface counterclockwise in the drawing.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (10, 0), (20, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.782 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -297.9593 | 14.4583634 | 1.5163 / 64.1 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -154.2588, x: -184.4469 | 11.7464684 | 1.5163 / 64.1 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -76.1672 | -7.6071043 | mirror | mirror inside the prism, half mirror, second one from the eye, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -154.2588, x: -184.4469 | 11.7464684 | mirror | mirror inside the prism, half mirror, first one from the eye, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -76.1672 | 3.6990077 | 1.7552 / 27.5 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -108.037 | 8.7298458 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 1.546780E-07 | 0 | 0 | 0 | 2.953030E-04 | 0 | 0 | 0 |
| 9 | 0 | 0 | 1.546780E-07 | 0 | 0 | 0 | 2.953030E-04 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 5.716 | 0 | 0 | decenter first |
| 4 | 0 | -19.7743033 | -18.894 | 0 | 0 | decenter first |
| 6 | 0 | 18.9367456 | 11.851 | 0 | 0 | decenter first |
| 8 | 0 | -20.9454487 | -11.851 | 0 | 0 | decenter first |
| 10 | 0 | 18.9367456 | 11.851 | 0 | 0 | decenter first |
| 12 | 0 | -0.0856863 | -8.752 | 0 | 0 | decenter first |
| 14 | 0 | 16.7395608 | -32.542 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.02 | printed | place of the image surface in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil. They meet within 0.038 to 0.047
  mm (rms diameter).
- The patent gives a focal length of 40 mm for every example. Near the middle ray the table gives
  33.4 mm across the fold (x) and 33.0 mm in the plane of the fold (y).
- Printed field: 40 degrees in all, in the direction across the fold (x). The other direction is
  not printed.
- The table prints -76.10692 for the radius of surface 6. It is the same face as surface 4,
  -76.1672.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
