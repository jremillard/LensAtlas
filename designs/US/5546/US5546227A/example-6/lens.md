# Head-mounted display eyepiece with half mirror, 50 degrees

- lens: US5546227A/example-6
- source: US5546227A
- example: Example 6 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.52
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. It has a lens in front of the prism, a
cemented lens, and a concave mirror of its own. The light of the display goes through the half
mirror or prism to a concave mirror and back to the half mirror, which sends it to the eye. The
focal length is 32.52 mm and the field 50 degrees.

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
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, pupil of the eye |
| 2 | sphere | 97.558 | 5 | 1.51633 / 64.1 |  |
| 3 | sphere | -172.872 | 0.5 | air |  |
| 4 | sphere | infinity | 15 | 1.51633 / 64.1 |  |
| 5 | sphere | infinity | 15 | 1.51633 / 64.1 | half mirror at 45 degrees, reflects here, drawn straight |
| 6 | sphere | infinity | 0.5 | air |  |
| 7 | sphere | 287.732 | 0.48 | 1.80518 / 25.4 |  |
| 8 | sphere | 95.395 | 6.925 | 1.51633 / 64.1 |  |
| 9 | sphere | -73.148 | 1 | air |  |
| 10 | sphere | -123.967 | -1 | mirror | mirror |
| 11 | sphere | -73.148 | -6.925 | 1.51633 / 64.1 |  |
| 12 | sphere | 95.395 | -0.48 | 1.80518 / 25.4 |  |
| 13 | sphere | 287.732 | -0.5 | air |  |
| 14 | sphere | infinity | -27 | 1.51633 / 64.1 |  |
| 15 | sphere | infinity | -0.659 | air | to the display |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 0.659 | mm | 0.09 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror stands at 45 degrees and turns
  the axis by 90 degrees; here the path is drawn straight, so the half mirror does nothing.
- The patent prints R/F = 3.81, the radius of the mirror over the focal length. The table gives
  3.81, with a focal length of 32.52 mm.
- Field: 50 x 38 degrees, as printed.
- The pupil of the eye is 8 mm wide in all examples.
- The patent prints the distances along its own axes X and Y, with signs. Here they are turned so
  that the light starts to the right; the radii are changed to fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
