# Camera finder eyepiece with adjustable focus (-2.5 to +1.5 diopters), 2 elements

- lens: US5066115A/example-1
- source: US5066115A
- example: Example 1 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Asahi: pentaprism and two lenses. Moving the last
lens fits the eyepiece to the eye of the user, from -2.5 to +1.5 diopters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 |
|---|---|
| 1 | 1.747 |
| 2 | 6.292 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 77.41 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 2 | infinity | 2 | air |  |
| 3 | 39.396 | 1.5 | 1.76182 / 26.5 | element 1 |
| 4 | 20.902 | d4 | air |  |
| 5 | 23 | 4 | 1.51633 / 64.1 | element 2 |
| 6 | -68.439 | 20.953 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing screen | position 1 | -2.5 | 1/m | 0.2 | printed | text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing screen | position 2 | 1.5 | 1/m | 0.2 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object on the focusing screen: the light reaches the eye with -2.64, 1.47
  diopters. The patent prints -2.5 and +1.5.
- The object is the picture on the focusing screen, 3.1 mm in front of the prism.
- The last thickness is the distance to the eye point in position 1.
- Example 1 prints r4 = 24.902. Used here: 20.902, as printed in claim 19 and as needed for the
  printed ratio r5/r4 = 1.100. With 24.902 the eyepiece would give +2.4 to +5.4 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
