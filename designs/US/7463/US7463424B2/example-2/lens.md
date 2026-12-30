# Wide-angle converter, 0.82 times, 4 elements

- lens: US7463424B2/example-2
- source: US7463424B2
- example: Numerical example 2, in text.md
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
| 1 | -152.989 | 1.2 | 1.563839 / 60.7 | element 1 |
| 2 | 20.755 | 3.88 | air |  |
| 3 | 102.745 | 2.17 | 1.805181 / 25.4 | element 2 |
| 4 | -53.656 | 1.09 | air |  |
| 5 | -37.844 | 1.47 | 1.805181 / 25.4 | element 3 |
| 6 | 129.833 | 0.21 | air |  |
| 7 | 28.975 | 2.64 | 1.517417 / 52.4 | element 4 |
| 8 | -40.831 | 0 | air | the camera lens follows |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification of the converter | surfaces 1 to 8, small angles | 0.82 |  | 0.01 | printed | AFOCAL MAGNIFICATION, numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses it in front of a zoom lens, the lens "main-lens" of this patent. The distance
  between the two is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
