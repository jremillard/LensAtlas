# Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 3 elements

- lens: US4664485A/example-3
- source: US4664485A
- example: Example 3 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Canon Kabushiki Kaisha: pentaprism and three lenses.
Moving the middle lens fits the eyepiece to the eye of the user, from -3 to +1 diopters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | d2 | d4 |
|---|---|---|
| 1 | 8.1 | 0.6 |
| 2 | 5 | 3.7 |
| 3 | 1.6 | 7.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 80 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | -52.31 | 1.2 | 1.69895 / 30.1 | element 1 |
| 4 | 153.41 | d4 | air |  |
| 5 | 64.01 | 3.5 | 1.713 / 53.8 | element 2 |
| 6 | -72.6 | 0.2 | air |  |
| 7 | 62.88 | 2 | 1.713 / 53.8 | element 3 |
| 8 | 161.92 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing plate | position 1 | -3 | 1/m | 0.2 | printed | Example 3 in text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing plate | position 2 | -1 | 1/m | 0.2 | printed | Example 3 in text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing plate | position 3 | 1 | 1/m | 0.2 | printed | Example 3 in text.md |
| element_2 | focal length of element 2 |  | 48.22 | mm | 0.193 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 140.07 mm as the focal length of element 3; the table gives 142.98 mm. The printed
  diopters follow from the table.
- Calculated for an object on the focusing plate: the light reaches the eye with -3.15, -1.02, 0.99
  diopters. The patent prints -3, -1, +1.
- The object is the picture on the focusing plate, 5 mm in front of the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
