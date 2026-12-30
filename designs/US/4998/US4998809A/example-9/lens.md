# Image stabilizer in front of a zoom lens, 4 elements

- lens: US4998809A/example-9
- source: US4998809A
- example: Example 9 in text.md
- type: afocal attachment
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An image stabilizer by Canon Kabushiki Kaisha from the patent "Image-stabilizing optical device". A
negative group (surfaces 1 to 6) and a positive lens (surfaces 7 to 8) of equal and opposite focal
length sit in front of a photographic lens. The light enters and leaves parallel. If the camera
shakes, the positive lens turns about a point and the picture stays in place.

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
| 1 | 69.64 | 11 | 1.71299 / 53.8 | element 1 |
| 2 | 341.45 | 0.2 | air |  |
| 3 | 141 | 3.2 | 1.66672 / 48.3 | element 2 |
| 4 | 53.96 | 10.92 | air |  |
| 5 | -147.33 | 2.8 | 1.6968 / 55.5 | element 3 |
| 6 | 74.65 | 6.835 | air |  |
| 7 | 85.72 | 10.3 | 1.60311 / 60.7 | element 4 |
| 8 | -141.3 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of surfaces 1 to 6 |  | -90 | mm | 0.36 | printed | Example 9 in text.md |
| f2 | focal length of surfaces 7 to 8 |  | 90 | mm | 0.36 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the index of the first lens is 1.71299, the
  patent text has 1.7299. Example 2 has 1.71299 / 53.8 for the same lens, and with it the printed
  focal length of -90 mm follows.
- The photographic lens behind it is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
