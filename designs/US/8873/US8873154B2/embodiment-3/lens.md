# Tele converter lens, 4 elements, 1.52 times

- lens: US8873154B2/embodiment-3
- source: US8873154B2
- example: Numerical Embodiment 3, in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A converter by Canon that is put in front of a television zoom lens. It makes the focal length 1.52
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
| 1 | 152.215 | 16.45 | 1.6204 / 60.29 | element 1 |
| 2 | -487.302 | 48.75 | air |  |
| 3 | -201.758 | 2.2 | 1.9037 / 31.32 | element 2 |
| 4 | 145.953 | 0.9 | 1.63560 / 22.7 | element 3 |
| 5 | 174.653 | 4 | 1.9229 / 18.90 | element 4 |
| 6 | 331.161 | 12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 1.52 |  | 0.093 | printed | numerical embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives the magnification 1.442, the patent prints 1.52. The light leaves the converter
  parallel, and the focal lengths of the single lenses follow within 2 %, so the table seems to be
  right.
- The last thickness is the space to the zoom lens behind it.
- The focal lengths of the single lenses in the table are up to 1 % shorter than the d line indices
  give. They seem to be for the e line.
- Surface 4 to 5 is a thin layer of a solid material ("GNL"). The lens table prints 1.0000 as its
  index. Table 1 of the patent gives 1.63560, and the printed focal length of the layer fits that.
- The table was read by an AI from the text of the patent and traced before it was taken.
