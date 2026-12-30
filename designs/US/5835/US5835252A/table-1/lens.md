# Ring projector for a planetarium dome with a hyperboloid mirror

- lens: US5835252A/table-1
- source: US5835252A
- example: Tables 1 and 2, FIG. 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 18.23
- wavelength_um: 0.546
- reading: AI

## Description

A projection system by Zeiss Jena that draws a ring picture, such as the skyline of a city, all
around the horizon of a planetarium. A laser beam is turned by a small mirror in the entrance pupil.
Thirteen lenses form a picture twice on the way and send the beam onto a convex mirror shaped like a
hyperboloid. This mirror throws it sideways to the dome, 20 degrees up to 20 degrees down, still as
a nearly parallel beam.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 546 nm. The Abbe numbers are calculated from the printed indexes at 480 and
  644 nm: 1.7230 and 1.7096, 1.8297 and 1.7975, 1.6599 and 1.6482.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Half field: 18.23 degrees.
- Image plane: none, the light leaves nearly parallel toward the dome.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.2 | air | entrance pupil, turning mirror of the laser, stop |
| 2 | sphere | -46.755 | 4 | 1.8127 / 25.2 |  |
| 3 | sphere | 99.574 | 6 | 1.6539 / 55.9 |  |
| 4 | sphere | -40.324 | 0.2 | air |  |
| 5 | sphere | 50.46 | 7 | 1.6539 / 55.9 |  |
| 6 | sphere | -93.635 | 0.2 | air |  |
| 7 | sphere | 39.945 | 6 | 1.6539 / 55.9 |  |
| 8 | sphere | -1288.435 | 5.07 | air |  |
| 9 | sphere | 15.901 | 9 | 1.6539 / 55.9 |  |
| 10 | sphere | -93.146 | 2 | 1.8127 / 25.2 |  |
| 11 | sphere | 10.238 | 6 | air |  |
| 12 | sphere | infinity | 13.5 | air | first intermediate picture |
| 13 | sphere | -80.974 | 4 | 1.7162 / 53.4 |  |
| 14 | sphere | -21.87 | 10 | air |  |
| 15 | sphere | 12.873 | 4 | 1.7162 / 53.4 |  |
| 16 | sphere | 76.506 | 0.2 | air |  |
| 17 | sphere | 6.784 | 4 | 1.7162 / 53.4 |  |
| 18 | sphere | 29.124 | 1.5 | 1.8127 / 25.2 |  |
| 19 | sphere | 3.041 | 2.13 | air |  |
| 20 | sphere | infinity | 2.13 | air | second focus |
| 21 | sphere | -3.866 | 2 | 1.8127 / 25.2 |  |
| 22 | sphere | -7.906 | 3 | 1.7162 / 53.4 |  |
| 23 | sphere | -5.831 | 0.2 | air |  |
| 24 | sphere | -37.738 | 3 | 1.7162 / 53.4 |  |
| 25 | sphere | -17.176 | 110 | air |  |
| 26 | conic | 25 | 76.6484 | mirror | convex hyperboloid mirror |
| 27 | sphere | infinity |  |  | image |

Materials are index at 546 nm / Abbe number for 546, 480 and 644 nm.

| surface | K |
|---|---|
| 26 | -1.2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dome_angle_1 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 9.61 degrees | -20 | deg | 0.15 | printed | Table 2 |
| dome_angle_2 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 10.47 degrees | -15 | deg | 0.15 | printed | Table 2 |
| dome_angle_3 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 11.38 degrees | -10 | deg | 0.15 | printed | Table 2 |
| dome_angle_4 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 12.34 degrees | -5 | deg | 0.15 | printed | Table 2 |
| dome_angle_5 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 13.36 degrees | 0 | deg | 0.15 | printed | Table 2 |
| dome_angle_6 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 14.45 degrees | 5 | deg | 0.15 | printed | Table 2 |
| dome_angle_7 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 15.61 degrees | 10 | deg | 0.15 | printed | Table 2 |
| dome_angle_8 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 16.87 degrees | 15 | deg | 0.15 | printed | Table 2 |
| dome_angle_9 | angle at which the light leaves the mirror, against the horizontal | middle ray, coming in at 18.23 degrees | 20 | deg | 0.15 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the surfaces 74 to 97 from the mirror to the laser. Here they are listed the
  way the light goes, so all radii have the other sign.
- The entrance pupil lies 24.2 mm in front of the first lens. The mirror vertex is 110 mm behind the
  last lens; its radius is 25 mm and its conic constant -1.2. This is in the text, not in the table.
- The ring uses angles from 9.61 to 18.23 degrees. The middle of the mirror stays dark.
- The angles in Table 2 count as positive for light that keeps on in the direction it had before the
  mirror. All nine follow from the table within 0.15 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
