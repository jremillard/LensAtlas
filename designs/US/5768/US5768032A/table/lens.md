# Lens for a liquid crystal projector with Fresnel field lens, F/2.4

- lens: US5768032A/table
- source: US5768032A
- example: Table, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with four elements of the Tessar type for a projector with a liquid crystal panel,
by the Industrial Technology Research Institute of Taiwan. A flat Fresnel lens in front of the panel
bends the light to the lens. The table runs from the screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.60721 | 10 | 1.7433 / 49.2 |  |
| 2 | 432.3881 | 9.86 | air |  |
| 3 | -116.9987 | 3.5 | 1.6477 / 33.8 |  |
| 4 | 48.35515 | 7.65 | air |  |
| 5 | 524.1694 | 4 | 1.6398 / 34.6 |  |
| 6 | 49.22544 | 15 | 1.7440 / 44.7 |  |
| 7 | -76.51684 | 93.95 | air |  |
| 8 | infinity | 2.1 | 1.4920 / 57.4 | field lens |
| 9 | -66 | 2.520155 | air | Fresnel surface, asphere |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_tessar | focal length of surfaces 1 to 7 |  | 123 | mm | 0.6 | printed | under the table, Ft |
| f_fresnel | focal length of the Fresnel lens, surfaces 8 to 9 |  | 132 | mm | 2.3 | printed | under the table, Ff |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 3 is printed as 116.9987 without a minus sign. With it the front lens has a focal length of
  66.5 mm, with -116.9987 it has 123.2 mm, as printed. So the sign is lost, and the lens is the
  usual hollow one of a Tessar.
- The Fresnel lens has an aspheric form that the patent does not give. Without it its focal length
  is 134.1 instead of the printed 132 mm.
- The patent prints 5.00 mm behind the Fresnel lens, up to the panel or its cover. For a distant
  screen the image lies at 2.52 mm, for a screen in about 6 m at 5 mm.
- A Fresnel surface is flat: light meets it at the vertex plane and is bent as if it had the slope
  of the printed curve at that height.
- The table was read by an AI from the text of the patent and traced before it was taken.
