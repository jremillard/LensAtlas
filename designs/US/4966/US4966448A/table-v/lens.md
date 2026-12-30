# Lens for all visible colors of four equal BAK1 glasses and a liquid, 10 inch, F/10

- lens: US4966448A/table-v
- source: US4966448A
- example: Table V, in text.md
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
| 1 | 689.7116 | 1.524 | 1.57250 / 57.55 | BAK1 |
| 2 | -1011.1232 | 0.0127 | air |  |
| 3 | 689.7116 | 1.524 | 1.57250 / 57.55 | BAK1 |
| 4 | -1011.1232 | 0.03302 | 1.85044 / 17.35 | Cargille liquid 850173 |
| 5 | 1011.1232 | 1.524 | 1.57250 / 57.55 | BAK1 |
| 6 | -689.7116 | 0.0127 | air |  |
| 7 | 689.7116 | 1.524 | 1.57250 / 57.55 | BAK1 |
| 8 | -1011.1232 | 254.7239 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 254 | mm | 3.3 | printed | text |
| image | image distance from the last surface | light from infinity | 254.7239 | mm | 1.019 | printed | Table v |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- The table gives a focal length of 10.118 inches; its image distance fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
