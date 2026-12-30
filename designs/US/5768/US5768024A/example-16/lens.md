# Eyepiece of a head-mounted display, prism with a tilted concave mirror, field 35 degrees, example 16

- lens: US5768024A/example-16
- source: US5768024A
- example: Example 16, in text.md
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
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.413 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 149.929, x: 58.77 | 39.526 | 1.5919 / 61.85 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -226.132, x: -255.234 | 19.9931013 | mirror | mirror inside the prism, concave mirror, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -100.909, x: -123.857 | -19.8598515 | air | light passes out of the prism or into the next lens, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -46.552 | -13.041 | 1.59 / 61.96 | surface 5 in the patent |
| 10 | sphere | 35.406 | -10 | 1.755 / 27.6 | surface 6 in the patent |
| 11 | sphere | -62.325 | -8.3705873 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2.23 | 29.902 | 7.564850E-07 | -2.223900E-09 | 0 | 0 | 0.325219 | -0.033102 | 0 | 0 |
| 5 | -27.508 | 5.585 | 1.356840E-10 | 1.618850E-11 | 0 | 0 | 15.2035 | 0.111233 | 0 | 0 |
| 7 | -26.0479 | -1.09234 | -4.886260E-07 | 1.752310E-11 | 0 | 0 | -0.407978 | -1.16031 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.49 | 25.4 | 0 | 0 | decenter first |
| 4 | 0 | -12.092 | -48.12 | 0 | 0 | decenter first |
| 6 | 0 | -23.4682394 | -31.55 | 0 | 0 | decenter first |
| 8 | 0 | 41.2734307 | 3.4 | 0 | 0 | decenter first |
| 12 | 0 | 2.2556073 | 4.98 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.06 | printed | place of the display in the table |
| alpha | angle between the mirror and the axis of the eye at the vertex of the mirror | field (0, 0) | 67.28 | deg | 0.1 | printed | alpha in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with the printed pupil of 8 mm. They meet within 0.019 to
  0.047 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.006 mm.
- The focal length is not printed. Near the middle ray the table gives 48.9 mm across the fold (x)
  and 45.9 mm in the plane of the fold (y).
- The patent gives Y, Z and a tilt for each face. Where a face is given "from No. 2 surface" (or
  No. 3, 4, 5), Z counts from the point behind that surface at its printed distance, not from the
  surface itself. All examples come out sharp and centered only this way.
- The field is printed as 35 degrees across and 26.6 degrees in the plane of the fold.
- Misprint corrected: behind surface 4 (the third face of the prism) there is air. The patent text
  repeats the glass 1.5919 / 61.85 there, but says that the lens behind it stands apart. With air
  the light is sharp to 0.03 mm, with glass it is not.
- The patent prints f_y/f_x = 1.6 for the prism alone, from a formula that it does not give. It is
  not compared.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
