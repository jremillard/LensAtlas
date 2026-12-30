# Binocular objective with steadied picture, 4 elements, 251 mm, f/5

- lens: US5661597A/embodiment-5
- source: US5661597A
- example: Embodiment 5 in text.md
- type: telescope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 251
- f_number: 5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Canon Kabushiki Kaisha from the patent "Image deflection apparatus". It has
4 elements with spherical surfaces only. The focal length is 251 mm at f/5, with a half field of 3.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.897 | 8.9 | 1.51633 / 64.2 | stop |
| 2 | -105.59 | 0.11 | air |  |
| 3 | -103.38 | 2.7 | 1.62004 / 36.3 | element 2 |
| 4 | -517.655 | 33.52 | air |  |
| 5 | 56.962 | 5 | 1.60311 / 60.7 | element 3 |
| 6 | 151.335 | 7.5 | air |  |
| 7 | 139.06 | 2 | 1.65844 / 50.9 | element 4 |
| 8 | 43.334 | 45 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 10 | infinity | 3.3 | 1.4165 / 52.2 | plate |
| 11 | infinity | 1.6 | 1.51633 / 64.2 | plate |
| 12 | infinity | 10 | air |  |
| 13 | infinity | 120 | 1.56883 / 56.3 | plate |
| 14 | infinity | 25.88326 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 251 | mm | 1 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A long lens for binoculars or a telescope with a steadied picture. Surfaces 9 to 12 are a liquid
  prism between two glass plates; tilting a plate bends the light against shaking. Drawn here in the
  middle position.
- The long glass block is the prism that turns the picture upright, drawn straight.
- The patent prints no back focus. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
