# Telescope lens for two colors, 60 inch

- lens: US4958919A/table-i
- source: US4958919A
- example: Table I, in text.md
- type: telescope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1524.0
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A usual pair of lenses for telescopes, shown by Lockheed for comparison with lenses that have a
layer of liquid.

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
| 1 | 987.16592 | 12.7 | 1.51680 / 64.17 | BK7 |
| 2 | -545.19322 | 0.254 | air |  |
| 3 | -549.76522 | 8.89 | 1.62004 / 36.37 | F2 |
| 4 | -1978.46442 | 1514.75948 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1524 | mm | 6.1 | printed | text |
| image | image distance from the last surface | light from infinity | 1514.7595 | mm | 6.059 | printed | Table i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- Focal length: the text gives an aperture of 6 inches at F/10, so 60 inches.
- Surface 2: the radius is printed as -21.6443 inches, the same as surface 3. It is -21.4643 here,
  two digits changed places: with it the focal length is 60.003 inches and the path difference falls
  from 0.09 to 0.02 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
