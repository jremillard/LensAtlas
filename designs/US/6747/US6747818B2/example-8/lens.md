# Document scanner lens of 4 elements, 63.63 mm, f/5.01, example 8

- lens: US6747818B2/example-8
- source: US6747818B2
- example: Example 8 in text.md
- type: document scanning lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 63.63
- f_number: 5.01
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanning lens by Ricoh Company Ltd. from the patent "Image forming lens, image forming
lens unit, original document reading module, apparatus and method, and image information processing
apparatus". It has 5 elements and 3 aspheric surfaces. The focal length is 63.63 mm at f/5.01. The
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
| 1 | 63.63 | 1e-06 | 5.01 | 4.694238 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 455.57 | air |  |
| 3 | 35.539 | 4.88 | 1.48749 / 70.44 | element 2 |
| 4 | 212.293 | 9.32 | air |  |
| 5 | -51.136 | 8 | 1.72825 / 28.32 | element 3 |
| 6 | 516.722 | 2.35 | air |  |
| 7 | 310.769 | 8 | 1.6935 / 53.34 | element 4, asphere |
| 8 | -42.331 | 67.1 | air |  |
| 9 | -51.91 | 2 | 1.53046 / 55.84 | element 5, asphere |
| 10 | 106.745 | d10 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.66708E-06 | -1.16532E-08 | 2.1479E-10 | -1.33775E-12 |
| 9 | 0 | -1.46868E-05 | 4.32801E-08 | -5.3563E-11 | 2.59883E-14 |
| 10 | 0 | -1.60498E-05 | 3.0802E-08 | -2.84394E-11 | 1.00585E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63.63 | mm | 0.255 | printed | Example 8 in text.md |
| m | magnification | from the document | -0.18898 |  | 0.00018898 | printed | example 8 in text.md |
| bf | back focus, in air | from the last surface | 4.66 | mm | 0.06 | printed | example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is followed by a flat shield glass (1.00 mm, 1.51680 / 64.20) in front of the sensor. Its
  place is not printed; the printed back focus is "converted to that in the air", so it is left out
  here. With it the image lies 0.34 mm further back.
- The printed values are for the e line: with the indices of the same glasses at 546 nm the focal
  length is 63.65 mm (printed 63.63) and the back focus 4.67 mm (printed 4.66). At the d line they
  come out as 63.72 and 4.69 mm.
- The document lies on the contact glass (surfaces 1 and 2). The distance from this glass to the
  lens is not printed; it was calculated from the printed magnification.
- The F-number is the working F-number at this magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
