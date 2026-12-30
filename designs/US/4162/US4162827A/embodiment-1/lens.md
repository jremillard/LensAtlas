# Indirect ophthalmoscopy lens, 3 elements, 100 mm

- lens: US4162827A/embodiment-1
- source: US4162827A
- example: Table in text.md
- type: indirect ophthalmoscopy lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A indirect ophthalmoscopy lens by Canon Kabushiki Kaisha from the patent "Wide angle objective for
ophthalmoscopic instrument". It has 3 elements with spherical surfaces only. The focal length is 100
mm, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it. It is the pupil of
  the eye in front of the lens.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7 | 9.57 | 1.7552 / 27.5 | element 1 |
| 2 | 76.56 | 76.56 | 1.617 / 62.8 | element 2 |
| 3 | -76.56 | 9.57 | 1.7552 / 27.5 | element 3 |
| 4 | -95.7 | 63.81698 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
