# Wide-angle converter, 0.82 times, 4 elements

- lens: US7463424B2/example-4
- source: US7463424B2
- example: Numerical example 4, in text.md
- type: wide-angle converter
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle converter by Canon Kabushiki Kaisha from the patent "Wide converter lens and image
pickup apparatus equipped with the wide converter lens". It is put in front of a video zoom lens and
makes its focal length 0.82 times as long. It has 4 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.537 | 1.37 | 1.516330 / 64.1 | element 1 |
| 2 | 22.393 | 3.7 | air |  |
| 3 | 194.908 | 2.19 | 1.784723 / 25.7 | element 2 |
| 4 | -44.315 | 2.54 | air |  |
| 5 | -39.055 | 0.87 | 1.755199 / 27.5 | element 3 |
| 6 | 110.538 | 0.5 | air |  |
| 7 | 30.262 | 2.93 | 1.516330 / 64.1 | element 4 |
| 8 | -42.793 | 0 | air | the camera lens follows |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification of the converter | surfaces 1 to 8, small angles | 0.82 |  | 0.01 | printed | AFOCAL MAGNIFICATION, numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses it in front of a zoom lens, the lens "main-lens" of this patent. The distance
  between the two is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
