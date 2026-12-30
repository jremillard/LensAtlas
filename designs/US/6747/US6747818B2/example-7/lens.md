# Document scanner lens of 4 elements, 73.20 mm, f/6.01, example 7

- lens: US6747818B2/example-7
- source: US6747818B2
- example: Example 7 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 73.2
- f_number: 6.01
- magnification: -0.23622
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 2 aspheric surfaces. The focal length is 73.2 mm at f/6.01. The
table gives 1 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d10 |
|---|---|---|---|---|
| 1 | 73.2 | 1e-06 | 6.01 | 4.697213 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 441.84 | air |  |
| 3 | 37.478 | 3.44 | 1.6968 / 55.46 | element 2 |
| 4 | 197.21 | 7.91 | air |  |
| 5 | -62.309 | 8 | 1.71736 / 29.5 | element 3 |
| 6 | 38.767 | 2.54 | air |  |
| 7 | 67.415 | 8 | 1.70154 / 41.15 | element 4 |
| 8 | -46.115 | 83.36 | air |  |
| 9 | -62.269 | 2 | 1.53046 / 55.84 | element 5, asphere |
| 10 | 277.552 | d10 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.76635E-06 | 6.30996E-09 | -1.85384E-12 | -5.96053E-16 |
| 10 | 0 | -4.68601E-06 | 1.26013E-09 | 3.19086E-12 | -1.87719E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73.2 | mm | 0.293 | printed | Example 7 in text.md |
| m | magnification | from the document | -0.23622 |  | 0.00023622 | printed | example 7 in text.md |
| bf | back focus, in air | from the last surface | 4.66 | mm | 0.06 | printed | example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is followed by a flat shield glass (1.00 mm, 1.51680 / 64.20) in front of the sensor. Its
  place is not printed; the printed back focus is "converted to that in the air", so it is left out
  here. With it the image lies 0.34 mm further back.
- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 73.22 mm (printed 73.2) and the back focus 4.67 mm (printed 4.66). At the d line they
  come out as 73.31 and 4.70 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
