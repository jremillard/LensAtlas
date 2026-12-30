# Head-mounted display eyepiece with half mirror, 50 degrees

- lens: US5546227A/example-4
- source: US5546227A
- example: Example 4 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.56
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. It has a lens in front of the prism and a
cemented lens with the mirror on its back, against color errors. The light of the display goes
through the half mirror or prism to a concave mirror and back to the half mirror, which sends it to
the eye. The focal length is 23.56 mm and the field 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Half field: 25 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | stop, pupil of the eye |
| 2 | sphere | 116.677 | 3 | 1.487 / 70.4 |  |
| 3 | sphere | -74.689 | 0.5 | air |  |
| 4 | sphere | infinity | 13 | 1.65031 / 54.9 |  |
| 5 | sphere | infinity | 14 | 1.65031 / 54.9 | half mirror at 45 degrees, reflects here, drawn straight |
| 6 | sphere | -80 | 1 | 1.7065 / 29.9 |  |
| 7 | sphere | 100 | 4 | 1.744 / 44.7 |  |
| 8 | sphere | -84.541 | -4 | mirror | mirror |
| 9 | sphere | 100 | -1 | 1.7065 / 29.9 |  |
| 10 | sphere | -80 | -24 | 1.65031 / 54.9 |  |
| 11 | sphere | infinity | -1 | air | to the display |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 1 | mm | 0.09 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror stands at 45 degrees and turns
  the axis by 90 degrees; here the path is drawn straight, so the half mirror does nothing.
- The patent prints R/F = 3.59, the radius of the mirror over the focal length. The table gives
  3.59, with a focal length of 23.56 mm.
- Field: 50 x 38 degrees, as printed.
- The pupil of the eye is 8 mm wide in all examples.
- The patent prints the distances along its own axes X and Y, with signs. Here they are turned so
  that the light starts to the right; the radii are changed to fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
