# Telephoto lens for visible light and infrared, 233 mm F/5.5556

- lens: US5781336A/table-5
- source: US5781336A
- example: Table 5, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 232.83
- f_number: 5.5556
- half_field_deg: 4.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that is sharp for visible light and for infrared up to 5.9 micrometers at the same time, by
Lockheed Martin, for reconnaissance and night vision. Six lenses, short for its focal length. All
lenses are crystals: magnesium oxide and calcium fluoride. From the patent "Method and system for
multi-spectral imaging in the visible and infrared spectrums".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are named. There is no index in the table.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 5.5556 (focal length divided by entrance pupil diameter).
- Half field: 4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.94644 | 3.72364 | MgO |  |
| 2 | 55.556506 | 9.31164 | CaF2 |  |
| 3 | -402.648166 | 2.54 | air |  |
| 4 | 57.632905 | 7.62 | CaF2 |  |
| 5 | -8781.43278 | 25.4 | air |  |
| 6 | infinity | 33.02 | air | stop |
| 7 | 119.299888 | 6.35 | MgO |  |
| 8 | 445.18072 | 3.81 | CaF2 |  |
| 9 | 34.959519 | 64.2366 | air |  |
| 10 | infinity | 2.54 | CaF2 |  |
| 11 | infinity | 44.621069 | air |  |

Materials are crystals: MgO is magnesium oxide, CaF2 calcium fluoride.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 587.6 nm | 232.834 | mm | 0.93 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The materials are named, not described by numbers. The patent prints 1.7405 to 1.6240 for
  magnesium oxide and 1.4348 to 1.39460 for calcium fluoride between 0.55 and 5.35 micrometers. This
  agrees with the usual formulas (Stephens and Malitson 1952 for MgO, Malitson 1963 for CaF2).
- The wavelength of the printed focal length is not given. The focal length of the table changes a
  little between visible light and infrared.
- Surface 10 is a plane. The conic constant of -5.7132 that the patent gives for it has no effect
  and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
