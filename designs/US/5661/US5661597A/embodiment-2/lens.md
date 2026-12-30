# Binocular objective with steadied picture, 5 elements, 248.9 mm, f/5

- lens: US5661597A/embodiment-2
- source: US5661597A
- example: Embodiment 2 in text.md
- type: telescope objective
- elements: 5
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
5 elements with spherical surfaces only. The focal length is 248.9 mm at f/5, with a half field of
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
| 1 | 103.91 | 5.09 | 1.62299 / 58.2 | element 1 |
| 2 | -4803.53 | 0.19 | air |  |
| 3 | 54.77 | 8.51 | 1.497 / 81.6 | element 2 |
| 4 | -514.24 | 9.38 | air |  |
| 5 | -215.3 | 2.1 | 1.51742 / 52.4 | element 3 |
| 6 | 96.44 | 7.98 | air |  |
| 7 | 228.79 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 47.07 | 21.21 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 10 | infinity | 3.3 | 1.4165 / 52.2 | plate |
| 11 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 12 | infinity | 20 | air |  |
| 13 | infinity | 122 | 1.56883 / 56.3 | plate |
| 14 | infinity | 38.37 | air |  |
| 15 | 70.38 | 4 | 1.70154 / 41.2 | element 5 |
| 16 | 240.7 | 20.87984 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 248.9 | mm | 0.996 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A long lens for binoculars or a telescope with a steadied picture. Surfaces 9 to 12 are a liquid
  prism between two glass plates; tilting a plate bends the light against shaking. Drawn here in the
  middle position.
- The long glass block is the prism that turns the picture upright, drawn straight.
- The patent prints no back focus. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
