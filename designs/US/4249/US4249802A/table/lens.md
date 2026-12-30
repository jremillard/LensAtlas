# Camera for the back of the eye, 30 degrees

- lens: US4249802A/table
- source: US4249802A
- example: Table, in text.md
- type: indirect ophthalmoscopy lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

The viewing path of a camera for the back of the eye, by Carl Zeiss. The first lens makes an upside
down picture of the retina, the next one sends the light on parallel and the last three make an
upright picture for the camera or the eyepiece. Light comes out of a normal eye in parallel beams.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 40 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.05 | 7 | 1.522489 / 59.48 |  |
| 2 | 31.623 | 4.8 | 1.522489 / 59.48 |  |
| 3 | 88.486 | 99.5 | air |  |
| 4 | infinity | 43 | 1.51680 / 64.17 | prism, drawn straight |
| 5 | infinity | 17 | air |  |
| 6 | 57.461 | 3.5 | 1.76180 / 26.95 |  |
| 7 | 139.24 | 15.3 | air |  |
| 8 | 143.3 | 3.5 | 1.76180 / 26.95 |  |
| 9 | infinity | 13.8 | air |  |
| 10 | 17.783 | 8.5 | 1.51680 / 64.17 |  |
| 11 | -25.119 | 3.1 | 1.784701 / 26.08 |  |
| 12 | 27.582 | 5.8 | air |  |
| 13 | -19.81 | 2 | 1.522489 / 59.48 |  |
| 14 | 20.684 | 8.5 | 1.582670 / 46.47 |  |
| 15 | -25.3 | 130.3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | eye that sees sharp at infinity | 130.3 | mm | 0.8 | printed | table, S7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: S1 = 40 mm is the distance from the eye to the first lens. The pupil of the eye is the stop
  there.
- Image: calculated 131.0, 0.5 % more than the printed 130.3. The patent itself allows 5 % for all
  numbers.
- The two lenses at the front have the same glass, so the light does not notice the surface between
  them. That is how it is printed.
- Focal length: not printed; the table gives 38.8 mm.
- Field: 30 degrees is the usual angle of view that the text wants to keep.
- The table was read by an AI from the text of the patent and traced before it was taken.
