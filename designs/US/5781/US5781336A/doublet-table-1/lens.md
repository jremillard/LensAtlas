# Doublet for visible light and infrared, 305 mm F/9.3605

- lens: US5781336A/doublet-table-1
- source: US5781336A
- example: Table 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 304.89
- f_number: 9.3605
- half_field_deg: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that is sharp for visible light and for infrared up to 5.9 micrometers at the same time, by
Lockheed Martin, for reconnaissance and night vision. A cemented-like pair with a thin air space.
All lenses are crystals: magnesium oxide and calcium fluoride. From the patent "Method and system
for multi-spectral imaging in the visible and infrared spectrums".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are named. There is no index in the table.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 9.3605 (focal length divided by entrance pupil diameter).
- Half field: 2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.795739 | 3.380549 | MgO |  |
| 2 | 54.745661 | 0.338055 | air |  |
| 3 | 52.999234 | 8.451372 | CaF2 |  |
| 4 | 3404.30358 | 293.3356 | air |  |

Materials are crystals: MgO is magnesium oxide, CaF2 calcium fluoride.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 587.6 nm | 304.886 | mm | 1.22 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The materials are named, not described by numbers. The patent prints 1.7405 to 1.6240 for
  magnesium oxide and 1.4348 to 1.39460 for calcium fluoride between 0.55 and 5.35 micrometers. This
  agrees with the usual formulas (Stephens and Malitson 1952 for MgO, Malitson 1963 for CaF2).
- The wavelength of the printed focal length is not given. The focal length of the table changes a
  little between visible light and infrared.
- The last printed thickness, 4 inches, is not the distance to the picture. The picture lies there
  where the last thickness ends here.
- The table was read by an AI from the text of the patent and traced before it was taken.
