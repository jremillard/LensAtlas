# Binocular objective with steadied picture, 4 elements, 250 mm, f/5

- lens: US5661597A/embodiment-6
- source: US5661597A
- example: Embodiment 6 in text.md
- type: telescope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 250
- f_number: 5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Canon Kabushiki Kaisha from the patent "Image deflection apparatus". It has
4 elements with spherical surfaces only. The focal length is 250 mm at f/5, with a half field of 3.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.223 | 10.13 | 1.497 / 81.6 | element 1 |
| 2 | -68.583 | 0.09 | air |  |
| 3 | -69.426 | 4.1 | 1.60311 / 60.7 | element 2 |
| 4 | -370.856 | 32.32 | air |  |
| 5 | 73.172 | 3.68 | 1.60311 / 60.7 | element 3 |
| 6 | 138.552 | 13.27 | air |  |
| 7 | 101.885 | 2 | 1.6393 / 44.9 | stop |
| 8 | 45.875 | 45.08 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 10 | infinity | 3.3 | 1.4165 / 52.2 | plate |
| 11 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 12 | infinity | 10 | air |  |
| 13 | infinity | 120 | 1.62004 / 36.3 | plate |
| 14 | infinity | 20.84291 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 250 | mm | 1 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A long lens for binoculars or a telescope with a steadied picture. Surfaces 9 to 12 are a liquid
  prism between two glass plates; tilting a plate bends the light against shaking. Drawn here in the
  middle position.
- The long glass block is the prism that turns the picture upright, drawn straight.
- The patent prints no back focus. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
