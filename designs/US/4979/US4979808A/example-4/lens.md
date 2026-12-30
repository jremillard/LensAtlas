# Small endoscope objective F/2.5, half field 50 degrees

- lens: US4979808A/example-4
- source: US4979808A
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.5
- half_field_deg: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

A few small lenses for the tip of an endoscope. A flat glass and a half-ball lens are cemented
behind the stop. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 2 | 0.692 | 0.07 | air |  |
| 3 | infinity | 0.3 | 1.84666 / 23.9 |  |
| 4 | 6 | 0.84 | 1.72916 / 54.7 |  |
| 5 | -0.824 | 0.05 | air |  |
| 6 | 1.814 | 1.3 | 1.72916 / 54.7 |  |
| 7 | -0.953 | 0.3 | 1.84666 / 23.9 |  |
| 8 | -21.633 | 0.513 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 0.869 | mm | 0.0035 | printed | Example 4 |
| bf | distance from the last surface to the image |  | 0.513 | mm | 0.003 | printed | Example 4 (f_B) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the group with the flat glass stands immediately behind the diaphragm. So the
  stop is taken at its first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
