# Telescope objective, 3 elements, 100 mm, f/12

- lens: US4190324A/embodiment-1
- source: US4190324A
- example: Definitive example in text.md
- type: telescope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 12
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic objective
lens". It has 3 elements with spherical surfaces only. The focal length is 100 mm at f/12, with a
half field of 1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.2096 | 1 | 1.51633 / 64.15 | element 1 |
| 2 | -28.8 | 0.049 | air |  |
| 3 | -28.573 | 0.417 | 1.6134 / 43.84 | element 2 |
| 4 | 23.5163 | 0.097 | air |  |
| 5 | 22.6201 | 1 | 1.53256 / 45.91 | element 3 |
| 6 | -79.7936 | 99.03856 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Definitive example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
