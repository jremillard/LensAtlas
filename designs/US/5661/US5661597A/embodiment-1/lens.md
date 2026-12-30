# Binocular objective with steadied picture, 5 elements, 249.9 mm, f/5

- lens: US5661597A/embodiment-1
- source: US5661597A
- example: Embodiment 1 in text.md
- type: telescope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 249.9
- f_number: 5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Canon Kabushiki Kaisha from the patent "Image deflection apparatus". It has
5 elements with spherical surfaces only. The focal length is 249.9 mm at f/5, with a half field of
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
| 1 | 95.3 | 5.2 | 1.51633 / 64.2 | element 1 |
| 2 | 2673.19 | 0.4 | air |  |
| 3 | 124.79 | 6 | 1.497 / 81.6 | element 2 |
| 4 | -186.65 | 10 | air |  |
| 5 | -130.1 | 2.6 | 1.60311 / 60.7 | element 3 |
| 6 | -1762.81 | 11.35 | air |  |
| 7 | -902.55 | 2 | 1.64769 / 33.8 | element 4 |
| 8 | 108.72 | 44.4 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 10 | infinity | 3.3 | 1.4165 / 52.2 | plate |
| 11 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 12 | infinity | 20 | air |  |
| 13 | infinity | 120 | 1.56883 / 56.3 | plate |
| 14 | infinity | 40.25 | air |  |
| 15 | 27.16 | 6 | 1.62299 / 58.2 | element 5 |
| 16 | 30.9 | 18.90958 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 249.9 | mm | 1 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A long lens for binoculars or a telescope with a steadied picture. Surfaces 9 to 12 are a liquid
  prism between two glass plates; tilting a plate bends the light against shaking. Drawn here in the
  middle position.
- The long glass block is the prism that turns the picture upright, drawn straight.
- The patent prints no back focus. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
