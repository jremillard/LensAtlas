# Document scanner lens of 4 elements, 42.25 mm, f/4.43, example 10

- lens: US6747818B2/example-10
- source: US6747818B2
- example: Example 10 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 42.25
- f_number: 4.43
- magnification: -0.11102
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 1 aspheric surface. The focal length is 42.25 mm at f/4.43. The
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
| 1 | 42.25 | 1e-06 | 4.43 | 10.70072 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 433.01 | air |  |
| 3 | 18.725 | 2.15 | 1.7945 / 45.39 | element 2 |
| 4 | 50.452 | 1.82 | air |  |
| 5 | -35.539 | 5.54 | 1.72825 / 28.32 | element 3 |
| 6 | 20.467 | 1.57 | air |  |
| 7 | 33.614 | 2.92 | 1.835 / 42.98 | element 4 |
| 8 | -29.292 | 28.43 | air |  |
| 9 | -13.555 | 1 | 1.53046 / 55.84 | element 5, asphere |
| 10 | -22.209 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.21483E-05 | 1.77589E-07 | -1.3033E-09 | 1.08288E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.25 | mm | 0.169 | printed | Example 10 in text.md |
| m | magnification | from the document | -0.11102 |  | 0.00011102 | printed | example 10 in text.md |
| bf | back focus, in air | from the last surface | 10.66 | mm | 0.06 | printed | example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 4 is missing in the text. 1.82 mm follows from the printed total length
  of 43.43 mm; the focal length and the back focus confirm it.
- The lens is followed by a flat shield glass (1.00 mm, 1.51680 / 64.20) in front of the sensor. Its
  place is not printed; the printed back focus is "converted to that in the air", so it is left out
  here. With it the image lies 0.34 mm further back.
- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 42.26 mm (printed 42.25) and the back focus 10.67 mm (printed 10.66). At the d line they
  come out as 42.30 and 10.70 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
