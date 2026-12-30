# Document scanner lens of 4 elements, 41.00 mm, f/4.40, example 9

- lens: US6747818B2/example-9
- source: US6747818B2
- example: Example 9 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.795
- f_number: 4.4
- magnification: -0.11102
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 1 aspheric surface. The focal length is 41.795 mm at f/4.4. The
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
| 1 | 41.795 | 1e-06 | 4.4 | 6.656764 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 433.44 | air |  |
| 3 | 17.338 | 2.37 | 1.7725 / 49.62 | element 2 |
| 4 | 61.199 | 3.53 | air |  |
| 5 | -32.82 | 1.14 | 1.80518 / 25.46 | element 3 |
| 6 | 20.606 | 1.38 | air |  |
| 7 | 47.18 | 5.58 | 1.834 / 37.34 | element 4 |
| 8 | -23.995 | 31.47 | air |  |
| 9 | -14.59 | 1 | 1.53046 / 55.84 | element 5, asphere |
| 10 | -26.33 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.57449E-06 | 2.01006E-07 | -1.47522E-09 | 8.45052E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | from the document | -0.11102 |  | 0.00011102 | printed | example 9 in text.md |
| bf | back focus, in air | from the last surface | 6.66 | mm | 0.06 | printed | example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is followed by a flat shield glass (1.00 mm, 1.51680 / 64.20) in front of the sensor. Its
  place is not printed; the printed back focus is "converted to that in the air", so it is left out
  here. With it the image lies 0.34 mm further back.
- **Doubtful values:** a ray tracer gives another value than this: `f` (calculated 41.8). The
  printed 41.00 is the value of example 3; magnification and back focus fit the table.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
