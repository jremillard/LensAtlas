# Telescope lens with a liquid between two glasses, 60 inch, FIG. 1

- lens: US5033831A/table-i
- source: US5033831A
- example: Table I, in text.md
- type: telescope objective
- elements: 3
- surfaces: sphere
- materials: model glass and liquid
- configurations: 1
- object: infinity
- focal_length_mm: 1524.0
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for telescopes by Lockheed with a thin layer of liquid between two glass lenses. The liquid
splits colors much more than glass, so cheap glasses are enough to bring three colors to the same
focus. This one is also in the patent US4958919A.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 447.421 | 16.51 | 1.5168 / 64.15 | BK7 |
| 2 | -596.6714 | 1.7018 | 1.5500 / 20.60 | Cargille liquid 550206 |
| 3 | -459.0288 | 8.89 | 1.6200 / 36.37 | F2 |
| 4 | 2130.2218 | 1477.01 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1524 | mm | 19.81 | printed | text |
| image | image distance from the last surface | light from infinity | 1477.01 | mm | 5.908 | printed | Table i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- Focal length: the text gives an aperture of 6 inches at F/10, so 60 inches. The table gives 59.27
  inches; its image distance fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
