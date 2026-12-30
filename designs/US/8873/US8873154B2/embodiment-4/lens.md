# Tele converter lens, 3 elements, 1.33 times

- lens: US8873154B2/embodiment-4
- source: US8873154B2
- example: Numerical Embodiment 4, in text.md
- type: converter lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A converter by Canon that is put in front of a television zoom lens. It makes the focal length 1.33
times as long. Light from a distant object leaves it parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.967 | 11.29 | 1.6779 / 55.34 | element 1 |
| 2 | -704.609 | 40.6 | air |  |
| 3 | -293.483 | 6.15 | 1.8900 / 19.15 | element 2 |
| 4 | -158.833 | 1 | air |  |
| 5 | -158.37 | 2.1 | 1.9037 / 31.32 | element 3 |
| 6 | 276.558 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 1.33 |  | 0.012 | printed | numerical embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the space to the zoom lens behind it.
- The focal lengths of the single lenses in the table are up to 1 % shorter than the d line indices
  give. They seem to be for the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
