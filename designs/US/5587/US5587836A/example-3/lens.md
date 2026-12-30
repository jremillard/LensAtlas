# Head-mounted display with tilted mirror and relay lens, 50 degrees

- lens: US5587836A/example-3
- source: US5587836A
- example: Example 3 in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 30.4
- wavelength_um: 0.58756
- reading: AI

## Description

Optics for a display worn on the head, by Olympus. A single free-form mirror in front of the eye
makes the picture large. A tilted free-form lens and a relay lens behind it bring the light of a
small display to the mirror. The relay lens slides along to change the angle of view between 50
and 30 degrees. This is the setting with 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives Y, Z and the angle of the first surfaces from the pupil of the eye. The shifts,
  tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 25), (0, -25), (19.5, 0), (19.5, -25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 46.398 | air | stop, pupil of the eye, surface 1 (exit pupil) in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -79.876, x: -55.948 | -31.734 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -24.621, x: -49.801 | -12.8812983 | 1.6204 / 60.3 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -6.478, x: -21.319 | -19.9905166 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -32.567 | -10.312 | 1.5163 / 64.1 | surface 5 in the patent |
| 10 | sphere | 15.342 | -1 | 1.7487 / 35.3 | surface 6 in the patent |
| 11 | sphere | 36.987 | -1.656 | air | surface 7 in the patent |
| 12 | sphere | -22.469 | -1 | 1.7618 / 26.6 | surface 8 in the patent |
| 13 | sphere | -12.446 | -10 | 1.5163 / 64.1 | surface 9 in the patent |
| 14 | sphere | 39.504 | -9.731 | air | surface 10 in the patent |
| 15 | sphere | -44.876 | -6 | 1.744 / 44.7 | surface 11 in the patent |
| 16 | sphere | 125.558 | -16.1562364 | air | surface 12 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.33957 | -0.833484 | -1.697300E-06 | 1.917650E-10 | 0 | 0 | -0.195091 | -0.367518 | 0 | 0 |
| 5 | -4.27242 | 0.134142 | -7.088800E-08 | 5.646080E-13 | 0 | 0 | 5.25884 | 4.51874 | 0 | 0 |
| 7 | -2.69688 | -0.825173 | 2.974140E-05 | 5.936090E-08 | 0 | 0 | 1.00676 | 0.967084 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -28.908 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -10.624 | 10.549 | 0 | 0 | decenter first |
| 6 | 0 | -8.6270698 | -14.7 | 0 | 0 | decenter first |
| 8 | 0 | -0.56747 | -36.099 | 0 | 0 | decenter first |
| 17 | 0 | 6.8136614 | 1.418 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis of the last lens surface to the place where the light of the listed fields is sharpest | see Fields | -16.156 | mm | 0.39 | printed | Example 3 in text.md, from Y and Z |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The light is traced from the eye to the display.
- Traced: light that fills the 4 mm pupil meets on the display within 0.03 to 0.07 mm (rms
  diameter) for the listed fields.
- Misprint: the term BP of surface 3 of the patent is printed as 0.451874 x 10^2. With it the
  light of more than about 15 degrees on one side misses the surface or spreads over about 1 mm.
  Used here: 0.451874 x 10^1, the same power of ten as for AP above it; then the whole printed
  field is sharp. 0.451874 alone would do as well, because the term is then too small to matter.
- For the narrow setting of 30 degrees the patent prints the place of the relay lens (surface 5 of
  the patent) in parentheses: Y -40.564, Z -7.163. The lens group then stands 14 mm nearer to the
  tilted lens, and the light is as sharp as here (0.06 to 0.13 mm).
- In the corner (19.5, -25) degrees some rays at the edge of the pupil miss a surface.
- The field is wider in y, which is the horizontal direction for the wearer.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
