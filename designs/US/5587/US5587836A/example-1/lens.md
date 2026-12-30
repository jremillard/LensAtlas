# Head-mounted display optics with relay lens, 50 and 30 degrees

- lens: US5587836A/example-1
- source: US5587836A
- example: Example 1 in text.md
- type: headset eyepiece
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 15 to 25
- wavelength_um: 0.5876
- reading: AI

## Description

Optics for a display worn on the head, by Olympus. A lens, a prism with a half mirror inside and a
cemented lens with a mirror on its back form the eyepiece. A relay lens brings the light of a small
display to it. A part of the relay lens slides along to change the angle of view between 50 and 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Half field: see the table.
- Image: surface 25, plane.

| position | half field (deg) | d16 | d24 |
|---|---|---|---|
| 1 | 25 | -35.881 | -36.069 |
| 2 | 15 | -8.419 | -63.532 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, pupil of the eye |
| 2 | sphere | 149.677 | 3 | 1.715 / 45.1 |  |
| 3 | sphere | -178.216 | 0.5 | air |  |
| 4 | sphere | infinity | 15 | 1.5163 / 64.1 | beam splitter prism |
| 5 | sphere | infinity | 17 | 1.5163 / 64.1 | half mirror at 45 degrees, reflects here, drawn straight |
| 6 | sphere | -75 | 0.5 | air |  |
| 7 | sphere | -1011.564 | 0.815 | 1.7618 / 26.6 |  |
| 8 | sphere | 116.617 | 5 | 1.5748 / 62.9 |  |
| 9 | sphere | -116.254 | -5 | mirror | mirror |
| 10 | sphere | 116.617 | -0.815 | 1.7618 / 26.6 |  |
| 11 | sphere | -1011.564 | -0.5 | air |  |
| 12 | sphere | -75 | -28 | 1.5163 / 64.1 | beam splitter prism, half mirror passed |
| 13 | sphere | infinity | -13 | air |  |
| 14 | sphere | 22.386 | -12 | 1.744 / 44.7 |  |
| 15 | sphere | 22.692 | -10 | air |  |
| 16 | sphere | infinity | d16 | air | flat mirror, drawn straight |
| 17 | sphere | -16.49 | -6.083 | 1.6441 / 48.4 |  |
| 18 | sphere | 19.392 | -13 | 1.7215 / 29.1 |  |
| 19 | sphere | 139.272 | -6.925 | air |  |
| 20 | sphere | 11.589 | -5.449 | 1.7448 / 42.8 |  |
| 21 | sphere | -19.833 | -9.078 | 1.487 / 70.4 |  |
| 22 | sphere | 19.568 | -0.1 | air |  |
| 23 | sphere | -46.545 | -8.418 | 1.5745 / 42.3 |  |
| 24 | sphere | 49.607 | d24 | air | to the display |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | distance of the display from the last surface | position 1 | 36.069 | mm | 0.8 | printed | Example 1 in text.md |
| bf_2 | distance of the display from the last surface | position 2 | 63.532 | mm | 1.1 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror (45 degrees) and the flat mirror
  are drawn straight.
- The patent prints the distances with signs along its own axes. Here they are turned so that the
  light starts to the right, and the radii are changed to fit.
- The paraxial image lies 36.80 and 64.50 mm behind the last surface. The printed distances, 36.069
  and 63.532 mm, are where the light of the outer half of the 4 mm wide pupil meets.
- The focal lengths are 31.21 and 56.46 mm. Their ratio is 1.81, printed R = 1.81.
- The glass behind the mirror (n_6) is printed as 1.7618 / 26.6. The light goes back through the
  same piece of glass as before the mirror, so it must be 1.5748 / 62.9 (n_5), which is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
