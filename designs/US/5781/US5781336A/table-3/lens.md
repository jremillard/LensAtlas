# Inverted telephoto lens for visible light and infrared, 154 mm F/3.7923

- lens: US5781336A/table-3
- source: US5781336A
- example: Table 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 154.12
- f_number: 3.7923
- half_field_deg: 11.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that is sharp for visible light and for infrared up to 5.9 micrometers at the same time, by
Lockheed Martin, for reconnaissance and night vision. Nine lenses with a diverging group in front.
All lenses are crystals: magnesium oxide and calcium fluoride. From the patent "Method and system
for multi-spectral imaging in the visible and infrared spectrums".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are named. There is no index in the table.

## System

- Object at infinity.
- Stop: surface 9.
- F-number 3.7923 (focal length divided by entrance pupil diameter).
- Half field: 11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.192 | MgO |  |
| 2 | -314.425584 | 12.749347 | air |  |
| 3 | -130.079775 | 8.70857 | CaF2 |  |
| 4 | 87.878666 | 127.607492 | air |  |
| 5 | -2907.4618 | 6.966857 | MgO |  |
| 6 | 170.710987 | 6.27017 | air |  |
| 7 | 147.662163 | 15.675427 | CaF2 |  |
| 8 | -109.361122 | 2.61257 | air |  |
| 9 | infinity | 2.61257 | air | stop |
| 10 | 95.271844 | 8.70857 | MgO |  |
| 11 | 71.293228 | 5.225143 | air |  |
| 12 | 77.480363 | 19.158857 | CaF2 |  |
| 13 | 1700.469802 | 173.819363 | air |  |
| 14 | 110.460485 | 31.350864 | CaF2 |  |
| 15 | -102.988491 | 5.225143 | air |  |
| 16 | -88.915011 | 6.966857 | MgO |  |
| 17 | 482.857048 | 5.225143 | air |  |
| 18 | 60.414357 | 20.90057 | CaF2 |  |
| 19 | 66.579674 | 73.614382 | air |  |

Materials are crystals: MgO is magnesium oxide, CaF2 calcium fluoride.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 587.6 nm | 154.117 | mm | 0.62 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The materials are named, not described by numbers. The patent prints 1.7405 to 1.6240 for
  magnesium oxide and 1.4348 to 1.39460 for calcium fluoride between 0.55 and 5.35 micrometers. This
  agrees with the usual formulas (Stephens and Malitson 1952 for MgO, Malitson 1963 for CaF2).
- The wavelength of the printed focal length is not given. The focal length of the table changes a
  little between visible light and infrared.
- The table was read by an AI from the text of the patent and traced before it was taken.
