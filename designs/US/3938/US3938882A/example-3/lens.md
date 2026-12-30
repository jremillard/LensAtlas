# Camera lens, 8 elements, 100 mm

- lens: US3938882A/example-3
- source: US3938882A
- example: Example 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High numerical aperture
intermediate wide angle objective". It has 8 elements with spherical surfaces only. The focal length
is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.135 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.623 | 6.17 | 1.49782 / 66.8 | element 1 |
| 2 | 69.596 | 9.2 | air |  |
| 3 | 234.65 | 4.75 | 1.51454 / 54.7 | element 2 |
| 4 | 64.373 | 12.02 | air |  |
| 5 | 108.9 | 23.57 | 1.834 / 37.2 | element 3 |
| 6 | -34888.149 | 6.52 | air |  |
| 7 | 91.838 | 21.75 | 1.788 / 47.5 | element 4 |
| 8 | -269.731 | 12.27 | air |  |
| 9 | -215.345 | 5 | 1.84666 / 23.9 | element 5 |
| 10 | 57.528 | 9.77 | 1.788 / 47.5 | element 6 |
| 11 | 79.998 | 13.67 | air |  |
| 12 | -87.823 | 10.6 | 1.7725 / 49.6 | element 7 |
| 13 | -62.057 | 0.25 | air |  |
| 14 | 182.638 | 14.45 | 1.816 / 46.8 | element 8 |
| 15 | -229.152 | 93.31269 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| f_a | focal length of the first two lenses | surfaces 1 to 4 | -92.05 | mm | 0.4 | printed | Example 3 in text.md |
| f_b | focal length of the first four lenses | surfaces 1 to 8 | 85.04 | mm | 0.35 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fourth and the fifth lens; its exact place in this space is
  not printed.
- Field: the text names an angle of view of 55 to 60 degrees for the lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
