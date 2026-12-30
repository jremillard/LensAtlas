# Eyepiece of a head-mounted display, prism with a tilted concave mirror, field 30 degrees, example 3

- lens: US5768024A/example-3
- source: US5768024A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 18.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53.1 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | sphere | 57.295 | 30.784 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -356.503, x: -233.239 | -19.2956691 | mirror | mirror inside the prism, concave mirror, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 206.104 | -22.6740779 | air | light passes out of the prism or into the next lens, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 31.5982 | -51.3318 | 2.347820E-07 | 7.228620E-11 | 0 | 0 | -0.669695 | -0.168105 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.597 | -36.46 | 0 | 0 | decenter first |
| 5 | 0 | -26.1147095 | -46.83 | 0 | 0 | decenter first |
| 7 | 0 | 14.2734375 | 27.25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.06 | printed | place of the display in the table |
| alpha | angle between the mirror and the axis of the eye at the vertex of the mirror | field (0, 0) | 53.54 | deg | 0.1 | printed | alpha in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 8 mm. They meet within 0.037 to
  0.059 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.008 mm.
- The focal length is not printed. Near the middle ray the table gives 53.6 mm across the fold (x)
  and 52.8 mm in the plane of the fold (y).
- The patent gives Y, Z and a tilt for each face. Where a face is given "from No. 2 surface" (or
  No. 3, 4, 5), Z counts from the point behind that surface at its printed distance, not from the
  surface itself. All examples come out sharp and centered only this way.
- The field is printed as 30 degrees across and 22.7 degrees in the plane of the fold.
- The table prints "AR -0.168105" as the last number of the mirror. It is BP: AR stands there
  already, and BP is missing.
- The patent prints f_y/f_x = 1.2 for the prism alone, from a formula that it does not give. It is
  not compared.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
