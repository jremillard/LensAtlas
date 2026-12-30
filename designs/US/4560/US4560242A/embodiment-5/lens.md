# Copier zoom lens, symmetrical, magnification 1, f/11.2

- lens: US4560242A/embodiment-5
- source: US4560242A
- example: Embodiment 5, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 232.2
- f_number: 11.2
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for office copiers, by Canon, that changes the size of the copy while original and paper keep
their distance. The two halves are mirror images. The patent prints this example only at
magnification 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent does not print the distances of original and paper. They were calculated here so that
  the image is sharp and the magnification is the printed one.

## System

- Object at a distance of 417.32 from surface 1.
- Stop: surface 9.
- F-number 11.2 (the effective one at magnification 1; printed for embodiment 1 only).
- Field: not given in the text.
- Image plane: the last thickness, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -325.32 | 4 | 1.56732/42.80 |  |
| 2 | -1236.6 | 1.71 | air |  |
| 3 | 62.05 | 12.5 | 1.77250/49.60 |  |
| 4 | 10851 | 3.64 | air |  |
| 5 | -1492.5 | 3.5 | 1.65412/39.70 |  |
| 6 | 46.85 | 3.66 | air |  |
| 7 | 84.89 | 5.5 | 1.66672/48.30 |  |
| 8 | 194.4 | 13.07 | air |  |
| 9 | infinity | 13.07 | air | stop |
| 10 | -194.4 | 5.5 | 1.66672/48.30 |  |
| 11 | -84.89 | 3.66 | air |  |
| 12 | -46.85 | 3.5 | 1.65412/39.70 |  |
| 13 | 1492.5 | 3.64 | air |  |
| 14 | -10851 | 12.5 | 1.77250/49.60 |  |
| 15 | -62.05 | 1.71 | air |  |
| 16 | 1236.6 | 4 | 1.56732/42.80 |  |
| 17 | 325.32 | 417.32 | air |  |

Materials are index / Abbe number. The table heads the index with nd.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval_sum | Petzval sum times the focal length |  | 0.051 |  | 0.002 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table stops after surface 14. The lens is symmetrical like the others, so the last three
  surfaces (first lens and its gap) are the mirror image of surfaces 1 to 3. With them the Petzval
  sum is 0.052; the patent prints 0.051.
- Focal length from the table: 232.2 mm. Original and paper are 930 mm apart.
- The table was read by an AI from the text of the patent and traced before it was taken.
