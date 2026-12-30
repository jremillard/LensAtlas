# Document scanner lens of 4 elements, 39.68 mm, f/4.35, example 2

- lens: US6747818B2/example-2
- source: US6747818B2
- example: Example 2 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 39.68
- f_number: 4.35
- magnification: -0.11102
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 1 aspheric surface. The focal length is 39.68 mm at f/4.35. The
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
| 1 | 39.68 | 1e-06 | 4.35 | 1.030276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 433.76 | air |  |
| 3 | 18.136 | 2.54 | 1.7725 / 49.62 | element 2 |
| 4 | 99.502 | 2.14 | air |  |
| 5 | -43.344 | 4.4 | 1.72825 / 28.32 | element 3 |
| 6 | 18.141 | 1.3 | air |  |
| 7 | 34.251 | 3.62 | 1.59551 / 39.22 | element 4 |
| 8 | -23.307 | 37.7 | air |  |
| 9 | -22.795 | 1 | 1.53046 / 55.84 | element 5, asphere |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 6.16139E-05 | -2.39719E-07 | 6.82553E-10 | -6.07709E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.68 | mm | 0.159 | printed | Example 2 in text.md |
| m | magnification | from the document | -0.11102 |  | 0.00011102 | printed | example 2 in text.md |
| bf | back focus, in air | from the last surface | 1 | mm | 0.06 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 39.69 mm (printed 39.68) and the back focus 1.01 mm (printed 1). At the d line they come
  out as 39.74 and 1.03 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
