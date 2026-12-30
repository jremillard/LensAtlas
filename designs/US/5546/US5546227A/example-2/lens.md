# Head-mounted display eyepiece with half mirror, 36 degrees

- lens: US5546227A/example-2
- source: US5546227A
- example: Example 2 in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.65
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. It has a prism with the half mirror inside;
its face at the eye is curved, and its far face is the mirror. The light of the display goes through
the half mirror or prism to a concave mirror and back to the half mirror, which sends it to the eye.
The focal length is 17.65 mm and the field 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Half field: 18 degrees.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, pupil of the eye |
| 2 | sphere | 60 | 12 | 1.51633 / 64.1 |  |
| 3 | sphere | infinity | 12 | 1.51633 / 64.1 | half mirror at 45 degrees, reflects here, drawn straight |
| 4 | sphere | -54.529 | -20 | mirror | mirror |
| 5 | sphere | infinity | -2 | air | to the display |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 2 | mm | 0.09 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror stands at 45 degrees and turns
  the axis by 90 degrees; here the path is drawn straight, so the half mirror does nothing.
- The patent prints R/F = 3.09, the radius of the mirror over the focal length. The table gives
  3.09, with a focal length of 17.65 mm.
- Field: 36 x 27 degrees, as printed.
- The pupil of the eye is 8 mm wide in all examples.
- The patent prints the distances along its own axes X and Y, with signs. Here they are turned so
  that the light starts to the right; the radii are changed to fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
