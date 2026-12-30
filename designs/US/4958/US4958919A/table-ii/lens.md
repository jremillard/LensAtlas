# Telescope lens for three colors, FK51 and KZFSN2, 60 inch

- lens: US4958919A/table-ii
- source: US4958919A
- example: Table II, in text.md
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

A pair of lenses for telescopes of two costly special glasses. Three colors meet. It is shown by
Lockheed for comparison with lenses that have a layer of liquid.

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
| 1 | 866.08412 | 17.78 | 1.48656 / 84.47 | FK51 |
| 2 | -388.366 | 0.254 | air |  |
| 3 | -395.732 | 8.89 | 1.55836 / 54.16 | KZFSN2 |
| 4 | -2205.1137 | 1509.65916 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1524 | mm | 6.1 | printed | text |
| image | image distance from the last surface | light from infinity | 1509.6592 | mm | 6.039 | printed | Table ii |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- Focal length: the text gives an aperture of 6 inches at F/10, so 60 inches.
- Surface 3: the radius is printed as -15.8000 inches. It is -15.5800 here, two digits changed
  places: with it the focal length is 59.998 inches, the image distance 59.428 (printed 59.4354) and
  the path difference 0.003 instead of 0.46 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
