# Endoscope objective in front of a fiber bundle, 89 degrees, 2 lenses

- lens: US4354734A/embodiment-6
- source: US4354734A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 44.62
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for the tip of an endoscope, by Olympus. A cover glass and a plano-convex lens are
cemented with the stop between them, and a second plano-convex lens sits on the end of the fiber
bundle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 44.62 degrees.
- Image: surface 5, plane. It is the end of the fiber bundle, cemented to the last lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.33 | 1.883 / 40.8 | stop, cemented |
| 3 | -1.691 | 0.18 | air |  |
| 4 | 1.68 | 1.768 | 1.883 / 40.8 |  |
| 5 | infinity | 0 | air | end face of the fiber bundle |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | header of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is scaled to the focal length 1.
- The image lies on the last glass surface.
- The angles at which the light through the middle of the stop falls on the fiber bundle were
  calculated for the four printed field angles. They agree with the printed ones within 0.1 degree.
- The table was read by an AI from the text of the patent and traced before it was taken.
