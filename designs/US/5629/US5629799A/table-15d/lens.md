# Telephoto lens with low-dispersion glass, 293 mm, f/2.9

- lens: US5629799A/table-15d
- source: US5629799A
- example: Table 15D in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.1
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Asahi Optical. It is the plain lens that the patent compares with or adds a
corrector to. The focal length is 293.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 101.1.
- Half field: 2.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.152 | 14.8 | 1.497 / 81.6 |  |
| 2 | -1148.125 | 2 | air |  |
| 3 | 111.252 | 11.8 | 1.497 / 81.6 |  |
| 4 | 440 | 10.33 | air |  |
| 5 | infinity | 5.5 | 1.72047 / 34.7 |  |
| 6 | 180.59 | 49.79 | air |  |
| 7 | 86.7 | 3 | 1.79952 / 42.2 |  |
| 8 | 42.69 | 14.5 | 1.62041 / 60.3 |  |
| 9 | 496.238 | 9.73 | air |  |
| 10 | -585.886 | 5 | 1.80518 / 25.4 |  |
| 11 | -97.81 | 3.2 | 1.58875 / 51.2 |  |
| 12 | 50.63 | 60.11 | air |  |
| 13 | 96.2 | 6.6 | 1.6968 / 55.5 |  |
| 14 | -80 | 2.7 | 1.53172 / 48.9 |  |
| 15 | 113.576 | 8.67 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 | plate |
| 17 | infinity | 72 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.1 | mm | 1.1724 | printed | Table 15D in text.md |
| bf | paraxial focus from the last surface |  | 72 | mm | 0.05 | printed | Table 15D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The comparison lens of the patent without steps.
- The printed "NA = 2.9" is the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
