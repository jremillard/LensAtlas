# Copier zoom lens, symmetrical, magnification 0.63 to 1, f/11.2

- lens: US4560242A/embodiment-3
- source: US4560242A
- example: Embodiment 3, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 240.2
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
- Stop: surface 8.
- F-number 11.2 (the effective one at magnification 1; printed for embodiment 1 only).
- Field: not given in the text.
- Image plane: the last thickness, calculated.

| position | object distance | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 430.91 | 6.47 | 12.84 | 12.84 | 6.47 | 430.91 |
| 2 | 538.68 | 16.75 | 2.55 | 2.55 | 16.75 | 323.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.71 | 3.5 | 1.5673/42.80 |  |
| 2 | 67.45 | d2 | air |  |
| 3 | 54.33 | 14 | 1.6667/48.30 |  |
| 4 | 1646.55 | 5.6 | 1.5955/39.20 |  |
| 5 | 42.61 | 2.27 | air |  |
| 6 | 61.62 | 5.5 | 1.6584/50.90 |  |
| 7 | 100.46 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -100.46 | 5.5 | 1.6584/50.90 |  |
| 10 | -61.62 | 2.27 | air |  |
| 11 | -42.61 | 5.6 | 1.5955/39.20 |  |
| 12 | -1646.55 | 14 | 1.6667/48.30 |  |
| 13 | -54.33 | d13 | air |  |
| 14 | -67.45 | 3.5 | 1.5673/42.80 |  |
| 15 | -80.71 | d15 | air |  |

Materials are index / Abbe number. The table heads the index with nd.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval_sum | Petzval sum times the focal length, magnification 1 |  | 0.095 |  | 0.0015 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal lengths from the table: 240.2, 225.1 mm. Original and paper stay 962 mm apart at every
  magnification, which confirms the printed gaps.
- The table was read by an AI from the text of the patent and traced before it was taken.
