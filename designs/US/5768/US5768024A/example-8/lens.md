# Eyepiece of a head-mounted display, prism with a tilted concave mirror, field 35 degrees, example 8

- lens: US5768024A/example-8
- source: US5768024A
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: a prism and two lenses. The light of a
small display enters the prism at its lower or upper side, goes to the tilted concave mirror on
its far side and from there through the near face to the eye. The table runs from the eye to the
display.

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
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30.091 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 83.071, x: 81.196 | 9.022 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | sphere | infinity | 24.577 | 1.5027 / 68.73 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -198.652, x: -136.845 | -50.3333324 | mirror | mirror inside the prism, concave mirror, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -1.5 | 1.755 / 27.6 | light passes out of the prism or into the next lens, surface 5 in the patent |
| 9 | anamorphic asphere | y: -193.685, x: -138.084 | -15.7660169 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 4.59 | -0.0811 | -7.701640E-09 | 7.635760E-11 | 0 | 0 | -10.6835 | 0.539891 | 0 | 0 |
| 6 | 1.762 | 13.841 | 2.799080E-07 | 1.601740E-12 | 0 | 0 | -0.00318503 | -1.00853 | 0 | 0 |
| 9 | 24.814 | 0.204 | 2.887250E-09 | 5.017730E-11 | 0 | 0 | 5.17891 | -1.6592 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 17.244 | 6.07 | 0 | 0 | decenter first |
| 5 | 0 | -15 | -36.92 | 0 | 0 | decenter first |
| 7 | 0 | 1.9290148 | -67.03 | 0 | 0 | decenter first |
| 10 | 0 | -12.8900825 | 58.91 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.06 | printed | place of the display in the table |
| alpha | angle between the mirror and the axis of the eye at the vertex of the mirror | field (0, 0) | 59.15 | deg | 0.1 | printed | alpha in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 8 mm. They meet within 0.028 to
  0.069 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.005 mm.
- The focal length is not printed. Near the middle ray the table gives 50.0 mm across the fold (x)
  and 47.6 mm in the plane of the fold (y).
- The patent gives Y, Z and a tilt for each face. Where a face is given "from No. 2 surface" (or
  No. 3, 4, 5), Z counts from the point behind that surface at its printed distance, not from the
  surface itself. All examples come out sharp and centered only this way.
- The field is printed as 35 degrees across and 26.6 degrees in the plane of the fold.
- The patent prints f_y/f_x = 1.36 for the prism alone, from a formula that it does not give. It
  is not compared.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
