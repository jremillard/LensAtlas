# Zoom viewfinder, 0.63 to 0.95 times

- lens: US4757336A/example-2
- source: US4757336A
- example: Example 2 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon Kabushiki Kaisha from the patent "View finder of variable magnification".
It has 4 elements and shows the scene 0.63 to 0.95 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 24.1 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d2 | d6 |
|---|---|---|---|
| 1 | 24.1 | 24.12 | 0.99 |
| 2 | 16.3 | 12.65 | 12.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -264.97 | 1.99 | 1.49171 / 57.4 | element 1 |
| 2 | 18.85 | d2 | air |  |
| 3 | 37.62 | 7 | 1.7725 / 49.6 | element 2 |
| 4 | -55.01 | 0.36 | air |  |
| 5 | -62.73 | 1.49 | 1.69895 / 30.1 | element 3 |
| 6 | -48.91 | d6 | air |  |
| 7 | -57.49 | 1.48 | 1.49171 / 57.4 | element 4 |
| 8 | 36.87 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.63 |  | 0.0063 | printed | Example 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.95 |  | 0.0095 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.634, 0.951 in the positions 1 to 2; the
  light reaches the eye with -0.00 diopters.
- Field: the head of the table prints 32.6 degrees at the low and 48.2 degrees at the high
  magnification as full angles; the order is reversed.
- The text prints d6 at the high magnification as 4.75. It is read as 12.21: the third lens moves by
  11.22 as in the other examples, and only then do the magnification 0.95 and parallel light follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
