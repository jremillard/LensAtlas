# Thin plastic reading lens of 2 diopters that sticks on curved sunglasses

- lens: US6170952B1/curved-2
- source: US6170952B1
- example: Table 3, in text.md
- type: reading lens
- elements: 1
- surfaces: toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 500.0
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A thin, soft segment of plastic that a user sticks on the inside of sunglasses to read. The front
has the shape of a strongly curved pane (Gargoyles brand), with different curves from left to right
and from top to bottom. The back has a curve for each direction so that the power is the same.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a color.

## System

- Object at infinity.
- Stop: not given in the text.
- F-number: not given in the text. No expected value depends on it. Use F/40 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 114.0714, x: 51.3588 | 0.88 | 1.53 | front, on the pane |
| 2 | y: 199.3392, x: 62.7126 | 500.0306 | air | back |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 500 | mm | 20 | printed | power 2 diopters, Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Here y is up and down, x is left and right.
- The index of the third column is printed as 1.630. It is 1.530, as in all others; with it the
  power is 2.00 diopters.
- The table itself gives 1.930 diopters for the horizontal direction.
- The patent prints the radii in inches and the thickness in mm. Radii were multiplied by 25.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
