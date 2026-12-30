# Copier zoom lens, symmetrical, magnification 0.63 to 1, f/11.2

- lens: US4560242A/embodiment-2
- source: US4560242A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 240.0
- f_number: 11.2
- magnification: -1 to -0.63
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
  the image is sharp and the magnification is the printed one: position 1 1, position 2 0.63.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number 11.2 (the effective one at magnification 1; printed for embodiment 1 only).
- Field: not given in the text.
- Image plane: the last thickness, calculated.

| position | object distance | d2 | d9 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 430.67 | 1.98 | 14.09 | 14.09 | 1.98 | 430.67 |
| 2 | 538.26 | 12.4 | 3.67 | 3.67 | 12.4 | 323.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.53 | 3.5 | 1.5673/42.80 |  |
| 2 | 171.04 | d2 | air |  |
| 3 | 94.82 | 5.7 | 1.6700/44.30 |  |
| 4 | 163.08 | 0.49 | air |  |
| 5 | 63.03 | 12.8 | 1.6667/48.30 |  |
| 6 | -683.57 | 2.73 | 1.5955/39.20 |  |
| 7 | 46.16 | 4.02 | air |  |
| 8 | 73.22 | 4.2 | 1.6584/50.90 |  |
| 9 | 88.93 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -88.93 | 4.2 | 1.6584/50.90 |  |
| 12 | -73.22 | 4.02 | air |  |
| 13 | -46.16 | 2.73 | 1.5955/39.20 |  |
| 14 | 683.57 | 12.8 | 1.6667/48.30 |  |
| 15 | -63.03 | 0.49 | air |  |
| 16 | -163.08 | 5.7 | 1.6700/47.30 |  |
| 17 | -94.82 | d17 | air |  |
| 18 | -171.04 | 3.5 | 1.5673/42.80 |  |
| 19 | -276.53 | d19 | air |  |

Materials are index / Abbe number. The table heads the index with nd.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval_sum | Petzval sum times the focal length, magnification 1 |  | 0.106 |  | 0.0015 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the Petzval sum 0.086 for this embodiment and 0.106 for embodiment 1. The tables
  give 0.106 and 0.086: the two numbers are exchanged in the print. The value above is the one that
  belongs to this table.
- Focal lengths from the table: 240.0, 224.7 mm. Original and paper stay 960 mm apart at every
  magnification, which confirms the printed gaps.
- The table was read by an AI from the text of the patent and traced before it was taken.
