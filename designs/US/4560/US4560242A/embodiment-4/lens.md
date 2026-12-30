# Copier zoom lens, symmetrical, magnification 0.63 to 1, f/11.2

- lens: US4560242A/embodiment-4
- source: US4560242A
- example: Embodiment 4, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 240.1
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
- Stop: surface 9.
- F-number 11.2 (the effective one at magnification 1; printed for embodiment 1 only).
- Field: not given in the text.
- Image plane: the last thickness, calculated.

| position | object distance | d2 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 430.34 | 7.55 | 12.21 | 12.21 | 7.55 | 430.34 |
| 2 | 538.04 | 17.84 | 1.92 | 1.92 | 17.84 | 322.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.91 | 3.5 | 1.5673/42.80 |  |
| 2 | 65.41 | d2 | air |  |
| 3 | 54.51 | 14 | 1.6667/48.30 |  |
| 4 | 883.87 | 0.2 | air |  |
| 5 | 772.77 | 5.6 | 1.5955/39.20 |  |
| 6 | 42.52 | 2.27 | air |  |
| 7 | 60.51 | 5.5 | 1.6584/50.90 |  |
| 8 | 97.3 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -97.3 | 5.5 | 1.6584/50.90 |  |
| 11 | -60.51 | 2.27 | air |  |
| 12 | -42.52 | 5.6 | 1.5955/39.20 |  |
| 13 | -772.77 | 0.2 | air |  |
| 14 | -883.87 | 14 | 1.6667/48.30 |  |
| 15 | -54.51 | d15 | air |  |
| 16 | -65.41 | 3.5 | 1.5673/42.80 |  |
| 17 | -77.91 | d17 | air |  |

Materials are index / Abbe number. The table heads the index with nd.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval_sum | Petzval sum times the focal length, magnification 1 |  | 0.089 |  | 0.0015 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal lengths from the table: 240.1, 225.1 mm. Original and paper stay 962 mm apart at every
  magnification, which confirms the printed gaps.
- The table was read by an AI from the text of the patent and traced before it was taken.
