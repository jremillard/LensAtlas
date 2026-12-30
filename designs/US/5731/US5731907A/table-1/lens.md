# Telescope objective with a liquid color corrector, 1519 mm, f/10

- lens: US5731907A/table-1
- source: US5731907A
- example: Table 1 in text.md
- type: telescope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1524
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective with two lenses, 6 inches wide, and a small corrector in the converging light.
The corrector is a thin film of a special liquid between two glass lenses. It takes away the rest of
the color fringes, so that a simple objective works like an apochromat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 753.3132 | 17.78 | 1.5168 / 64.16 | element 1 |
| 2 | -637.286 | 0.0508 | air |  |
| 3 | -637.286 | 10.16 | 1.620041 / 36.36 | element 2 |
| 4 | -4687.697 | 1016 | air |  |
| 5 | -552.1706 | 5.08 | 1.805182 / 25.43 | element 3 |
| 6 | 788.1874 | 1.2319 | 1.64269 / 13.49 | liquid 642134, element 4 |
| 7 | 101132.894 | 6.35 | 1.744002 / 44.71 | element 5 |
| 8 | -444.1444 | 487.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1524 | mm | 6 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 487.35 | mm | 0.15 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table in inches. All lengths are multiplied by 25.4.
- The patent prints the focal length as "approximately 60 inches" (1524 mm). The table gives 1519.1
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
