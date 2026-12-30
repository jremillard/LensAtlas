# Thin plastic reading lens of 2.5 diopters that sticks on sunglasses, flat on one side

- lens: US6170952B1/plano-2-5
- source: US6170952B1
- example: Table 4, in text.md
- type: reading lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 400.0
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A thin, soft segment of plastic that a user sticks on the inside of sunglasses to read. It holds by
itself and can be taken off. This version is flat before it is stuck on and bends to the shape of
the glasses.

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
| 1 | 212.1154 | 0.9 | 1.53 | front |
| 2 | infinity | 399.6295 | air | back |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 16 | printed | power 2.5 diopters, Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Before it is stuck on, the segment is flat on the back.
- The patent prints the radii in inches and the thickness in mm. Radii were multiplied by 25.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
