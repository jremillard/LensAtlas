# Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 3 elements

- lens: US4664485A/example-4
- source: US4664485A
- example: Example 4 in text.md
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
| 1 | 6.1 | 0.9 |
| 2 | 4 | 3 |
| 3 | 1.7 | 5.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 80 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | -41.05 | 1.2 | 1.68893 / 31.1 | element 1 |
| 4 | 95.17 | d4 | air |  |
| 5 | 61.74 | 3.2 | 1.713 / 53.8 | element 2 |
| 6 | -69.1 | 0.2 | air |  |
| 7 | 88.02 | 2 | 1.713 / 53.8 | element 3 |
| 8 | -220.5 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing plate | position 1 | -3 | 1/m | 0.2 | printed | Example 4 in text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing plate | position 2 | -1 | 1/m | 0.2 | printed | Example 4 in text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing plate | position 3 | 1 | 1/m | 0.2 | printed | Example 4 in text.md |
| element_2 | focal length of element 2 |  | 46.2 | mm | 0.185 | printed | text.md |
| element_3 | focal length of element 3 |  | 88.47 | mm | 0.354 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object on the focusing plate: the light reaches the eye with -3.13, -1.02, 1.02
  diopters. The patent prints -3, -1, +1.
- The object is the picture on the focusing plate, 5 mm in front of the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
