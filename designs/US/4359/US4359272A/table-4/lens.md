# Telephoto lens, 7 elements, 390.84 mm

- lens: US4359272A/table-4
- source: US4359272A
- example: TABLE IV in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.84
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Balcon Industries (Vivitar) that focuses inside: only the second group
moves. Its glasses are chosen for small color errors without crystals. It has seven elements. The
patent prints no focal length; the table gives 391 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.095 | 9.29 | 1.5182 / 58.96 | element 1 |
| 2 | -206.993 | 0.3 | air |  |
| 3 | 103.224 | 10.48 | 1.5182 / 58.96 | element 2 |
| 4 | -144.685 | 4 | 1.7495 / 35.04 | element 3 |
| 5 | 152.525 | 80.7 | air |  |
| 6 | -756.922 | 12 | 1.84666 / 23.83 | element 4 |
| 7 | -87.747 | 2.5 | 1.8042 / 46.5 | element 5 |
| 8 | 110.923 | 37.61 | air |  |
| 9 | -274.269 | 3.9 | 1.51742 / 52.1 | element 6 |
| 10 | -44.799 | 15.33 | air |  |
| 11 | -35.219 | 2.5 | 1.7725 / 49.62 | element 7 |
| 12 | -90.351 | 77.62215 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The focal length here is calculated from the
  table. The claims print the same table again, and the light on the axis is sharp, so the numbers
  fit together.
- The table prints 2.7495 as index of lens 3; claim 10 has the right 1.7495.
- The table was read by an AI from the text of the patent and traced before it was taken.
