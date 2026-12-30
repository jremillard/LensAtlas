# Document scanner lens of 4 elements, 41.08 mm, f/4.80, example 1

- lens: US6747818B2/example-1
- source: US6747818B2
- example: Example 1 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.08
- f_number: 4.8
- magnification: -0.11102
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements with spherical surfaces only. The focal length is 41.08 mm at f/4.8.
The table gives 1 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d10 |
|---|---|---|---|---|
| 1 | 41.08 | 1e-06 | 4.8 | 1.032714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 431.42 | air |  |
| 3 | 17.3 | 2.34 | 1.713 / 53.94 | element 2 |
| 4 | 62.62 | 1.8 | air |  |
| 5 | -43.884 | 4.84 | 1.62004 / 36.3 | element 3 |
| 6 | 16.577 | 2.22 | air |  |
| 7 | 31.3 | 2.79 | 1.60311 / 60.69 | element 4 |
| 8 | -25.973 | 39.91 | air |  |
| 9 | -35.734 | 1 | 1.53046 / 55.84 | element 5 |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.08 | mm | 0.164 | printed | Example 1 in text.md |
| m | magnification | from the document | -0.11102 |  | 0.00011102 | printed | example 1 in text.md |
| bf | back focus, in air | from the last surface | 1.01 | mm | 0.06 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 41.09 mm (printed 41.08) and the back focus 1.02 mm (printed 1.01). At the d line they
  come out as 41.12 and 1.03 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
