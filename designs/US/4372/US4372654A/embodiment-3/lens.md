# Zoom lens, 13 elements, 71.4 to 147 mm, f/4

- lens: US4372654A/embodiment-3
- source: US4372654A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 147
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Telephoto zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 71.4 to 147 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|
| 1 | 71.4 | 2.635 | 25.177 | 8.785 | 56.36667 |
| 2 | 102.47 | 18.849 | 15.535 | 2.213 | 56.36722 |
| 3 | 147 | 30.149 | 1.701 | 4.747 | 56.36707 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.073 | 6.3 | 1.61272 / 58.58 | element 1 |
| 2 | -76.188 | 2.2 | 1.6727 / 32.17 | element 2 |
| 3 | 521.12 | 0.1 | air |  |
| 4 | 85.191 | 4 | 1.58913 / 61.25 | element 3 |
| 5 | -647.477 | d5 | air |  |
| 6 | -1347.387 | 3.8 | 1.78472 / 25.7 | element 4 |
| 7 | -41.465 | 1.5 | 1.6968 / 55.46 | element 5 |
| 8 | 57.285 | 2.88 | air |  |
| 9 | -50.391 | 1.5 | 1.6968 / 55.46 | element 6 |
| 10 | 176.105 | d10 | air |  |
| 11 | 51.821 | 1.5 | 1.6727 / 32.17 | element 7 |
| 12 | 24.94 | 5.2 | 1.51823 / 58.96 | element 8 |
| 13 | -101.94 | d13 | air |  |
| 14 | 48.054 | 3.8 | 1.51633 / 64.15 | element 9 |
| 15 | 156.159 | 0.1 | air |  |
| 16 | 19.664 | 4.3 | 1.51633 / 64.15 | element 10 |
| 17 | 31.396 | 6.47 | air |  |
| 18 | 154.692 | 3.56 | 1.7552 / 27.53 | element 11 |
| 19 | 21.92 | 4.88 | air |  |
| 20 | 31.084 | 4.84 | 1.60717 / 40.36 | element 12 |
| 21 | -27.453 | 3.08 | air |  |
| 22 | -19.659 | 1.5 | 1.63854 / 55.46 | element 13 |
| 23 | -121.73 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | Embodiment 3 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the changing spaces prints the shortest focal length as 7.14. The head of the table
  has 71.4, and that follows from the numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
