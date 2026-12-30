# Eyepiece of a head-mounted display, prism with a tilted concave mirror, field 35 degrees, example 9

- lens: US5768024A/example-9
- source: US5768024A
- example: Example 9, in text.md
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
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.25 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 82.662 | 9.967 | 1.4965 / 69.36 | surface 2 in the patent |
| 4 | sphere | -101.884 | 1.967 | air | surface 3 in the patent |
| 5 | sphere | -101.337 | 9.5 | 1.5163 / 64.15 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -213.81, x: -128.219 | -55.7079539 | mirror | mirror inside the prism, concave mirror, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -5.076 | 1.7538 / 27.65 | light passes out of the prism or into the next lens, surface 6 in the patent |
| 10 | sphere | -236.972 | -14.2661474 | air | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 1.364 | 10.298 | 2.762310E-07 | -6.660960E-12 | 0 | 0 | -0.0309059 | -1.37769 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 17.24 | 4.22 | 0 | 0 | decenter first |
| 6 | 0 | -2.364 | -44.85 | 0 | 0 | decenter first |
| 8 | 0 | -11.9722449 | -66.89 | 0 | 0 | decenter first |
| 11 | 0 | -18.2976007 | 63.8 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.3 | printed | place of the display in the table |
| alpha | angle between the mirror and the axis of the eye at the vertex of the mirror | field (0, 0) | 49.37 | deg | 0.1 | printed | alpha in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 8 mm. They meet within 0.035 to
  0.076 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.238 mm.
- The focal length is not printed. Near the middle ray the table gives 47.3 mm across the fold (x)
  and 48.2 mm in the plane of the fold (y).
- The patent gives Y, Z and a tilt for each face. Where a face is given "from No. 2 surface" (or
  No. 3, 4, 5), Z counts from the point behind that surface at its printed distance, not from the
  surface itself. All examples come out sharp and centered only this way.
- The field is printed as 35 degrees across and 26.6 degrees in the plane of the fold.
- The patent prints f_y/f_x = 1.53 for the prism alone, from a formula that it does not give. It
  is not compared.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
