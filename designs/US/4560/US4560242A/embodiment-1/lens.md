# Copier zoom lens, symmetrical, magnification 0.61 to 1, f/11.2

- lens: US4560242A/embodiment-1
- source: US4560242A
- example: Embodiment 1, in text.md
- type: copying lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 230.0
- f_number: 11.2
- magnification: -1 to -0.61
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for office copiers, by Canon, that changes the size of the copy while original and paper keep
their distance. The two halves are mirror images. To make a smaller copy the inner lenses of both
halves move towards the stop by the same amount, and the whole lens is shifted.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent does not print the distances of original and paper. They were calculated here so that
  the image is sharp and the magnification is the printed one: position 1 1, position 2 0.86,
  position 3 0.61.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number 11.2 (the effective one at magnification 1; printed for embodiment 1 only).
- Field: not given in the text.
- Image plane: the last thickness, calculated.

| position | object distance | d2 | d9 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 394.16 | 6.1 | 12.31 | 12.31 | 6.1 | 394.16 |
| 2 | 428.86 | 6.96 | 11.45 | 11.45 | 6.96 | 359.68 |
| 3 | 503.7 | 15.62 | 2.79 | 2.79 | 15.62 | 284.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1130.16 | 4.1 | 1.5673/42.80 |  |
| 2 | 445.11 | d2 | air |  |
| 3 | 272.83 | 6.57 | 1.6825/44.70 |  |
| 4 | 2688.99 | 12.31 | air |  |
| 5 | 60.94 | 15.54 | 1.6667/48.30 |  |
| 6 | -594.38 | 5.34 | 1.6129/37.00 |  |
| 7 | 46.05 | 3.86 | air |  |
| 8 | 70.96 | 3.83 | 1.7234/38.00 |  |
| 9 | 98.16 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -98.16 | 3.83 | 1.7234/38.00 |  |
| 12 | -70.96 | 3.86 | air |  |
| 13 | -46.05 | 5.34 | 1.6129/37.00 |  |
| 14 | 594.38 | 15.54 | 1.6667/48.30 |  |
| 15 | -60.94 | 12.31 | air |  |
| 16 | -2688.99 | 6.57 | 1.6825/44.70 |  |
| 17 | -272.83 | d17 | air |  |
| 18 | -445.11 | 4.1 | 1.5673/42.80 |  |
| 19 | 1130.16 | d19 | air |  |

Materials are index / Abbe number. The table heads the index with nd.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval_sum | Petzval sum times the focal length, magnification 1 |  | 0.086 |  | 0.0015 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 5.54 for D14. The lens is symmetrical and 140 mm long according to the text; both
  ask for 15.54, as D5. With it the lens keeps its distance between original and copy at all three
  magnifications (928 mm within 0.8 mm).
- The patent prints the Petzval sum 0.106 for this embodiment and 0.086 for embodiment 2. The tables
  give 0.086 and 0.106: the two numbers are exchanged in the print. The value above is the one that
  belongs to this table.
- Focal lengths from the table: 230.0, 228.5, 213.4 mm. Original and paper stay 928 mm apart at
  every magnification, which confirms the printed gaps.
- The table was read by an AI from the text of the patent and traced before it was taken.
