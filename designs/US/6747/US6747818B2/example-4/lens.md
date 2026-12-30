# Document scanner lens, 38.90 mm, f/4.50, example 4

- lens: US6747818B2/example-4
- source: US6747818B2
- example: Example 4 in text.md
- type: document scanning lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 38.9
- f_number: 4.5
- magnification: -0.11102
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 4 elements and 3 aspheric surfaces. The focal length is 38.9 mm at f/4.5. The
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

| position | focal length | object distance | F-number | d8 |
|---|---|---|---|---|
| 1 | 38.9 | 1e-06 | 4.5 | 1.054218 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 428.19 | air |  |
| 3 | 38.353 | 6.22 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 24.257 | 4.5 | air | asphere |
| 5 | 69.817 | 3.28 | 1.48749 / 70.44 | element 3 |
| 6 | -17.301 | 42.65 | air |  |
| 7 | -18.025 | 2 | 1.53046 / 55.84 | element 4, asphere |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.31404E-05 | -1.84115E-07 | -6.12936E-10 | 1.35889E-12 |
| 4 | 0 | -4.3214E-05 | -2.17569E-07 | 3.5037E-10 | 8.11068E-12 |
| 7 | 0 | 6.36218E-05 | -2.74719E-07 | 1.09686E-09 | -1.03521E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Example 4 in text.md |
| m | magnification | from the document | -0.11102 |  | 0.00011102 | printed | example 4 in text.md |
| bf | back focus, in air | from the last surface | 1 | mm | 0.06 | printed | example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 38.91 mm (printed 38.9) and the back focus 1.00 mm (printed 1). At the d line they come
  out as 39.01 and 1.05 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
