# Binocular objective with steadied picture, 2 elements, 248.9 mm, f/5

- lens: US5661597A/embodiment-9
- source: US5661597A
- example: Embodiment 9 in text.md
- type: telescope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 248.9
- f_number: 5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Canon Kabushiki Kaisha from the patent "Image deflection apparatus". It has
2 elements with spherical surfaces only. The focal length is 248.9 mm at f/5, with a half field of
3.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.441 | 7.27 | 1.51633 / 64.2 | element 1 |
| 2 | -114.619 | 0.13 | air |  |
| 3 | -113.201 | 2.5 | 1.64769 / 33.8 | element 2 |
| 4 | -332.564 | 132.21 | air |  |
| 5 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 6 | infinity | 3.3 | 1.4165 / 52.2 | plate |
| 7 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 8 | infinity | 10 | air |  |
| 9 | infinity | 120 | 1.56883 / 56.3 | plate |
| 10 | infinity | 20.80361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 248.9 | mm | 0.996 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A long lens for binoculars or a telescope with a steadied picture. Surfaces 5 to 8 are a liquid
  prism between two glass plates; tilting a plate bends the light against shaking. Drawn here in the
  middle position.
- The long glass block is the prism that turns the picture upright, drawn straight.
- The patent prints no back focus. It is calculated.
- The index of the prism is printed as 1.56833. Used here: 1.56883, as in the other examples and as
  its Abbe number 56.3 wants. The focal length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
