# Camera finder eyepiece with adjustable focus (-3 to +1 diopters), 4 elements

- lens: US4664485A/example-5
- source: US4664485A
- example: Example 5 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Canon Kabushiki Kaisha: focusing plate, condenser
lens, pentaprism and three lenses. Moving the middle lens fits the eyepiece to the eye of the user,
from -3 to +1 diopters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1e-06 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | d8 | d10 |
|---|---|---|
| 1 | 7.7 | 0.5 |
| 2 | 4.4 | 3.8 |
| 3 | 0.7 | 7.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 | plate or prism, drawn straight |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 6.4 | 1.65844 / 50.9 | element 1 |
| 4 | -66.41 | 1.6 | air |  |
| 5 | infinity | 81.04 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 6 | infinity | 1.6 | air |  |
| 7 | 276.46 | 3 | 1.51633 / 64.1 | element 2 |
| 8 | -60.63 | d8 | air |  |
| 9 | -49.45 | 1.2 | 1.72825 / 28.5 | element 3 |
| 10 | 86.53 | d10 | air |  |
| 11 | 52.53 | 4 | 1.713 / 53.8 | element 4 |
| 12 | -67.89 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing plate | position 1 | -3 | 1/m | 0.2 | printed | Example 5 in text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing plate | position 2 | -1 | 1/m | 0.2 | printed | Example 5 in text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing plate | position 3 | 1 | 1/m | 0.2 | printed | Example 5 in text.md |
| element_2 | focal length of element 2 |  | 96.6 | mm | 0.386 | printed | text.md |
| element_4 | focal length of element 4 |  | 42.13 | mm | 0.169 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object on the focusing plate: the light reaches the eye with -3.13, -1.02, 0.99
  diopters. The patent prints -3, -1, +1.
- The object is the picture on the front face of the focusing plate, so its distance from surface 1
  is zero (entered as 0.000001 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
