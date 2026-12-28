# Projection lens, 4 elements, 525.09 mm

- lens: US4744641A/table-1
- source: US4744641A
- example: Table 1 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 525.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minnesota Mining and Manufacturing Company from the patent "Telephoto lens
assembly for overhead projector". It has 4 elements with spherical surfaces only. The focal length
is 525.09 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 59.27 behind surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 543.9 | 6 | 1.6204 / 60.33 | element 1 |
| 2 | 94.11 | 24.21 | air |  |
| 3 | 230.1 | 12 | 1.6477 / 33.85 | element 2 |
| 4 | -3264.78 | 109.27 | air |  |
| 5 | -144.09 | 3.65 | 1.7174 / 29.51 | element 3 |
| 6 | -578.4 | 0 | air |  |
| 7 | 838.2 | 12.7 | 1.5168 / 64.17 | element 4 |
| 8 | -91 | 754.1474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 525.09 | mm | 2.1 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US04744641-1.zmx` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The patent numbers the surfaces from the stage of the overhead projector to the screen. The far
  side, where the light is nearly parallel, is behind surface 8, so trace it from there.
