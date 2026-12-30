# Small endoscope objective F/2.8, half field 60 degrees

- lens: US4979808A/example-2
- source: US4979808A
- example: Example 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.8
- half_field_deg: 60.0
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

- Object at a distance of 10 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 2 | 0.964 | 0.07 | air |  |
| 3 | infinity | 0.3 | 1.84666 / 23.9 |  |
| 4 | infinity | 0.8 | 1.72916 / 54.7 |  |
| 5 | -0.82 | 0.05 | air |  |
| 6 | 5.515 | 0.9 | 1.72916 / 54.7 |  |
| 7 | -0.998 | 0.3 | 1.84666 / 23.9 |  |
| 8 | -2.824 | 0.879 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.013 | mm | 0.0035 | printed | Example 2 |
| bf | distance from the last surface to the image |  | 0.879 | mm | 0.003 | printed | Example 2 (f_B) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the group with the flat glass stands immediately behind the diaphragm. So the
  stop is taken at its first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
