# Eyepiece of a head-mounted display, prism with a tilted concave mirror, field 35 degrees, example 2

- lens: US5768024A/example-2
- source: US5768024A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: a prism with three curved or flat faces.
The light of a small display enters the prism at its lower or upper side, goes to the tilted
concave mirror on its far side and from there through the near face to the eye. The table runs
from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives for each surface its shift Y and Z and its tilt, from the surface before it or
  from a named surface. The shifts, tilts and distances here were calculated from these numbers. A
  positive printed tilt turns the surface counterclockwise in the drawing.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30.048 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 74.481 | 35.475 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -276.247, x: -169.609 | -3.476 | mirror | mirror inside the prism, concave mirror, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | -22.5174213 | air | light passes out of the prism or into the next lens, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -4.69544 | 22.4925 | 4.763250E-13 | 3.658770E-11 | 0 | 0 | -64.7839 | 0.25757 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.504 | 12.7 | 0 | 0 | decenter first |
| 4 | 0 | -13.949 | -30 | 0 | 0 | decenter first |
| 6 | 0 | -6.0206086 | -50.93 | 0 | 0 | decenter first |
| 8 | 0 | 36.8208415 | 36.98 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.06 | printed | place of the display in the table |
| alpha | angle between the mirror and the axis of the eye at the vertex of the mirror | field (0, 0) | 72.7 | deg | 0.1 | printed | alpha in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 8 mm. They meet within 0.011 to
  0.113 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.003 mm.
- The focal length is not printed. Near the middle ray the table gives 47.9 mm across the fold (x)
  and 48.0 mm in the plane of the fold (y).
- The patent gives Y, Z and a tilt for each face. Where a face is given "from No. 2 surface" (or
  No. 3, 4, 5), Z counts from the point behind that surface at its printed distance, not from the
  surface itself. All examples come out sharp and centered only this way.
- The field is printed as 35 degrees across and 26.6 degrees in the plane of the fold.
- Misprint corrected: K_x of the mirror is -4.695438, the table of this example has 4.695438.
  Example 20 repeats the same mirror with the minus sign, and with it the spots in the corners are
  several times smaller.
- Examples 19 and 20 of the patent are the prisms of examples 1 and 2 with a second prism, for a
  look at the outside world. They have no picture plane and are not in LensAtlas.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
