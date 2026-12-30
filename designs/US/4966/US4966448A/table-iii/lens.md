# Lens for all visible colors of four equal SK10 glasses and a liquid, 10 inch, F/10

- lens: US4966448A/table-iii
- source: US4966448A
- example: Table III, in text.md
- type: telescope objective
- elements: 5
- surfaces: sphere
- materials: model glass and liquid
- configurations: 1
- object: infinity
- focal_length_mm: 254.0
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Lockheed whose four glass lenses are all alike, so they are cheap to make. Two of them are
turned round. A thin layer of liquid in the middle takes away the color errors from 0.48 to 0.8
micrometers.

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
| 1 | 792.77464 | 1.524 | 1.62280 / 56.90 | SK10 |
| 2 | -984.38716 | 0.0127 | air |  |
| 3 | 792.77464 | 1.524 | 1.62280 / 56.90 | SK10 |
| 4 | -984.38716 | 0.03302 | 1.85044 / 17.35 | Cargille liquid 850173 |
| 5 | 984.38716 | 1.524 | 1.62280 / 56.90 | SK10 |
| 6 | -792.77464 | 0.0127 | air |  |
| 7 | 792.77464 | 1.524 | 1.62280 / 56.90 | SK10 |
| 8 | -984.38716 | 252.03658 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 254 | mm | 1.02 | printed | text |
| image | image distance from the last surface | light from infinity | 252.0366 | mm | 1.008 | printed | Table iii |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
