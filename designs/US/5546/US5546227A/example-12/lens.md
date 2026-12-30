# Head-mounted display eyepiece with half mirror, 30 degrees

- lens: US5546227A/example-12
- source: US5546227A
- example: Example 12 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.93
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. It has a prism and a flat-backed lens with
the mirror on its curved side. The light of the display goes through the half mirror or prism to a
concave mirror and back to the half mirror, which sends it to the eye. The focal length is 27.93 mm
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
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 24 | 1.5163 | beam splitter cube, half mirror passed |
| 3 | sphere | infinity | 2 | 1.5163 |  |
| 4 | sphere | -84.704 | -2 | mirror | mirror |
| 5 | sphere | infinity | -24 | 1.5163 | beam splitter cube, half mirror reflects |
| 6 | sphere | infinity | -10.5 | air | to the display |
| 7 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers for this example.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 10.5 | mm | 0.3 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The half mirror stands at 45 degrees and turns
  the axis by 90 degrees; here the path is drawn straight, so the half mirror does nothing.
- The patent prints R/F = 3.2, the radius of the mirror over the focal length. The table gives 3.03,
  with a focal length of 27.93 mm.
- The field is 30 degrees for the long side of the display, 14.55 mm.
- The pupil of the eye is 8 mm wide in all examples.
- The patent prints all distances as positive. They are negative here behind the mirror.
- Doubtful: `bf`. The table gives 10.78 mm to the display, the patent prints 10.500 mm. It also
  prints R/F = 3.2 where the table gives 3.03. In all other examples both numbers fit. No single
  changed digit explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
