# Document scanner lens of 4 elements, 70.29 mm, f/6.22, example 6

- lens: US6747818B2/example-6
- source: US6747818B2
- example: Example 6 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 70.29
- f_number: 6.22
- magnification: -0.23622
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 1 aspheric surface. The focal length is 70.29 mm at f/6.22. The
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
| 1 | 70.29 | 1e-06 | 6.22 | 1.053458 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 441.07 | air |  |
| 3 | 34.071 | 3.27 | 1.60311 / 60.69 | element 2 |
| 4 | 321.127 | 5.26 | air |  |
| 5 | -65.711 | 8 | 1.72342 / 37.99 | element 3 |
| 6 | 38.825 | 2.45 | air |  |
| 7 | 71.413 | 8 | 1.6968 / 55.46 | element 4 |
| 8 | -46.983 | 89 | air |  |
| 9 | -42.383 | 4.29 | 1.53046 / 55.84 | element 5, asphere |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 7.50222E-06 | -7.35149E-09 | 5.82164E-12 | -1.46608E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.29 | mm | 0.281 | printed | Example 6 in text.md |
| m | magnification | from the document | -0.23622 |  | 0.00023622 | printed | example 6 in text.md |
| bf | back focus, in air | from the last surface | 1.01 | mm | 0.06 | printed | example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 70.32 mm (printed 70.29) and the back focus 1.04 mm (printed 1.01). At the d line they
  come out as 70.41 and 1.05 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
