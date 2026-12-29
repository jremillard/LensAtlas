# Drawing attachment for a microscope, zoom 1 to 2 times

- lens: US4000935A/table-2
- source: US4000935A
- example: Table II, in text.md
- type: microscope system
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment that lets a person see a sheet of paper beside the microscope and the specimen at the
same time, to draw it, by American Optical. The first group makes a small picture of the paper, the
middle group moves to change its size from 1 to 2 times, and the last group makes the light
parallel. A beam splitter then sends it into the microscope between the objective and the tube lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel. The last thickness is the distance to the beam
  splitter.

| position | object distance | d12 | d17 |
|---|---|---|---|
| 1 | 340.44 | 8.666 | 35.141 |
| 2 | 334.4 | 19.705 | 31.043 |
| 3 | 312.01 | 46.712 | 26.429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.433 | 4.198 | 1.62031 / 38.08 |  |
| 2 | -10.512 | 1.5 | 1.69669 / 56.14 |  |
| 3 | -59.686 | 2.715 | air |  |
| 4 | -20.47 | 1.5 | 1.80491 / 25.42 |  |
| 5 | 8.118 | 2.958 | air |  |
| 6 | 38.937 | 1.5 | 1.64752 / 33.85 |  |
| 7 | 7.623 | 4.477 | 1.69339 / 53.34 |  |
| 8 | -13.646 | 20 | air |  |
| 9 | 34.337 | 2 | 1.80491 / 25.42 |  |
| 10 | infinity | 1 | air |  |
| 11 | 34.337 | 2 | 1.80491 / 25.42 |  |
| 12 | infinity | d12 | air |  |
| 13 | -203.119 | 2.925 | 1.80491 / 25.42 |  |
| 14 | -18.726 | 2 | 1.49776 / 66.90 |  |
| 15 | 23.298 | 1 | air |  |
| 16 | -12.45 | 2 | 1.51105 / 60.41 |  |
| 17 | -92.496 | d17 | air |  |
| 18 | -267.019 | 3 | 1.80491 / 25.42 |  |
| 19 | 39.612 | 4 | 1.62032 / 60.28 |  |
| 20 | -58.372 | 0.27 | air |  |
| 21 | 97.32 | 4 | 1.62032 / 60.28 |  |
| 22 | -60.216 | 19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zoom_2 | size of the paper compared with position 1 | position 2 | 1.3 |  | 0.03 | printed | Table II |
| zoom_3 | size of the paper compared with position 1 | position 3 | 2 |  | 0.01 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are the ones that the patent calls 1X, 1.3X and 2X.
- The object distance is the sum of the printed S1 = 291 (paper to a plane in front of the lens,
  probably a mirror) and S2. The sum of S7 and S8 is one thickness: the first picture of the paper
  lies between them.
- Traced: in all three positions the light leaves parallel, and the sizes are 1, 1.32 and 2.00.
- Indices are from Table I, lengths from Table II of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
