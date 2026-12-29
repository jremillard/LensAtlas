# Stereo microscope zoom system, 8 elements

- lens: US6853494B2/table
- source: US6853494B2
- example: The table of the patent
- type: microscope zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo microscope zoom system by Leica Microsystems (Schweiz) AG from the patent "Zoom system". It
has 8 elements with spherical surfaces only. It is afocal: parallel light enters and parallel light
leaves. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1 mm for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | angular magnification | d3 | d6 | d9 |
|---|---|---|---|---|
| 1 | not given | 31.65 | 14.7 | 2.65 |
| 2 | 1 | 23.18 | 2.64 | 23.18 |
| 3 | not given | 2 | 15.35 | 31.65 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.48 | 2 | 1.72342 / 37.95 | element 1 |
| 2 | 18.62 | 3.5 | 1.497 / 81.63 | element 2 |
| 3 | -176.25 | d3 | air |  |
| 4 | -123.57 | 2 | 1.57956 / 53.87 | element 3 |
| 5 | 12.93 | 3 | 1.76182 / 26.52 | element 4 |
| 6 | 19.69 | d6 | air |  |
| 7 | -19.69 | 3 | 1.76182 / 26.52 | element 5 |
| 8 | -12.93 | 2 | 1.57956 / 53.87 | element 6 |
| 9 | 123.57 | d9 | air |  |
| 10 | 176.25 | 3.5 | 1.497 / 81.63 | element 7 |
| 11 | -18.62 | 2 | 1.72342 / 37.95 | element 8 |
| 12 | -29.48 | 10 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 2 | 1 |  | 0.051 | printed | text, 1:1 magnification |

## Printed but not compared

- Zoom factor "6X": the table gives 2.418 / 0.404 = 5.99.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
