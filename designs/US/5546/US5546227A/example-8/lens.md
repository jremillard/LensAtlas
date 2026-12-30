# Head-mounted display eyepiece with half mirror, 30 degrees

- lens: US5546227A/example-8
- source: US5546227A
- example: Example 8 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.35
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. It has a lens of high index in front of the
prism and a concave mirror. The light of the display goes through the half mirror or prism to a
concave mirror and back to the half mirror, which sends it to the eye. The focal length is 28.35 mm
and the field 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Half field: 15 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22 | air | stop, pupil of the eye |
| 2 | sphere | 70.973 | 2 | 1.8829 |  |
| 3 | sphere | -183.579 | 1 | air |  |
| 4 | sphere | infinity | 24 | 1.5163 | beam splitter cube, half mirror passed |
| 5 | sphere | infinity | 2 | air |  |
| 6 | sphere | -73.319 | -2 | mirror | mirror |
| 7 | sphere | infinity | -24 | 1.5163 | beam splitter cube, half mirror reflects |
| 8 | sphere | infinity | -0.971 | air | to the display |
| 9 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers for this example.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 0.971 | mm | 0.09 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror stands at 45 degrees and turns
  the axis by 90 degrees; here the path is drawn straight, so the half mirror does nothing.
- The patent prints R/F = 2.6, the radius of the mirror over the focal length. The table gives 2.59,
  with a focal length of 28.35 mm.
- The field is 30 degrees for the long side of the display, 14.55 mm.
- The pupil of the eye is 8 mm wide in all examples.
- The patent prints all distances as positive. They are negative here behind the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
