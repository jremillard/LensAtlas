# Overhead projector lens with two add-on lenses, 530 mm, f/9.5

- lens: US4350415A/with-auxiliary-lenses
- source: US4350415A
- example: Table, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 530.28
- f_number: 9.52
- magnification: -7.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for overhead projectors by 3M. The two inner lenses are the ordinary 14 inch lens.
The two outer ones are added to make a 20 inch lens, so that the projector can stand farther from
the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 179.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.65 | 7 | 1.523/58.6 |  |
| 2 | 120.6 | 5 | air |  |
| 3 | 105 | 8 | 1.523/58.6 |  |
| 4 | 153.5 | 127 | air |  |
| 5 | -153.5 | 7 | 1.523/58.6 |  |
| 6 | -107 | 8 | air |  |
| 7 | -82.8 | 7 | 1.523/58.6 |  |
| 8 | -162.87 | 294.408 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 530.28 | mm | 2.12 | printed | Table, in text.md |
| bf | paraxial image behind the last surface |  | 294.408 | mm | 1 | printed | Table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts from the lens next to the sheet (lens 1) to the screen, but prints all radii
  with the other sign. The table here runs from the screen, so the surfaces are in the order R8 to
  R1. Lens 1 then has the printed focal length of about -332 mm, lens 4 the printed 1096 mm, and the
  light from the screen comes to a focus at the printed 294.4 mm.
- The other printed distance, 656.326 mm, is that from lens 4 to the focus on the screen side.
- A mirror between the inner lenses turns the light by 90 degrees. It is left out; the space of
  127.0 mm is the whole way.
- Field: half the diagonal of the sheet on the projector, printed as 254 x 254 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
