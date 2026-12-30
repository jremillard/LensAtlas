# Document scanner lens, 61.62 mm, f/4.80, example 5

- lens: US6747818B2/example-5
- source: US6747818B2
- example: Example 5 in text.md
- type: document scanning lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 61.62
- f_number: 4.8
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 6 elements and 2 aspheric surfaces. The focal length is 61.62 mm at f/4.8. The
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

| position | focal length | object distance | F-number | d12 |
|---|---|---|---|---|
| 1 | 61.62 | 1e-06 | 4.8 | 1.040924 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 438.65 | air |  |
| 3 | 35.901 | 8 | 1.7433 / 49.22 | element 2 |
| 4 | 76.694 | 2.43 | air |  |
| 5 | -64.307 | 8 | 1.68893 / 31.16 | element 3 |
| 6 | 34.79 | 0.58 | air |  |
| 7 | 54.494 | 8 | 1.834 / 37.34 | element 4 |
| 8 | -319.753 | 0.1 | air |  |
| 9 | 109.219 | 8 | 1.48749 / 70.44 | element 5 |
| 10 | -45.001 | 70.04 | air | asphere |
| 11 | -38.671 | 2.58 | 1.53046 / 55.84 | element 6, asphere |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.13841E-07 | -7.22203E-10 | -4.79523E-11 | 1.38768E-13 |
| 11 | 0 | 9.80652E-06 | -1.78814E-08 | 2.17574E-11 | -9.08966E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.62 | mm | 0.246 | printed | Example 5 in text.md |
| m | magnification | from the document | -0.18898 |  | 0.00018898 | printed | example 5 in text.md |
| bf | back focus, in air | from the last surface | 1 | mm | 0.06 | printed | example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is printed as 0.018898 and was read as 0.18898, as in the other examples for
  this reading width. Only then does the printed back focus follow.
- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 61.64 mm (printed 61.62) and the back focus 1.01 mm (printed 1). At the d line they come
  out as 61.73 and 1.04 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
