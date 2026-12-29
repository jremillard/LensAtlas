# Stereo microscope zoom lens, 11 elements

- lens: US6816321B2/table-3
- source: US6816321B2
- example: Table 3
- type: microscope zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo microscope zoom lens by Leica Microsystems (Schweiz) AG from the patent "Afocal zoom for
use in microscopes". It has 11 elements with spherical surfaces only. It is afocal: parallel light
enters and parallel light leaves. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: an entrance pupil diameter of 27 at the strongest magnification.
- Half field: 11.59 degrees at the weakest magnification.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | angular magnification | D1 | D2 | D3 |
|---|---|---|---|---|
| 1 | 6.76 | 49.35 | 5.26 | 50.13 |
| 2 | 0.34 | 9.02 | 88.89 | 6.83 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.52 | 5.07 | 1.497 / 81.6 | element 1 |
| 2 | -42.42 | 2 | 1.744 / 44.8 | element 2 |
| 3 | -312.91 | 0.1 | air |  |
| 4 | 76.5 | 4.05 | 1.497 / 81.6 | element 3 |
| 5 | -102.65 | D1 | air |  |
| 6 | -46.18 | 1.5 | 1.48749 / 70.2 | element 4 |
| 7 | 20.39 | 1.96 | air |  |
| 8 | -46.61 | 1.2 | 1.62041 / 60.3 | element 5 |
| 9 | 13.6 | 2.67 | 1.7847 / 26.3 | element 6 |
| 10 | 40.59 | D2 | air |  |
| 11 | 44.2 | 2.35 | 1.497 / 81.6 | element 7 |
| 12 | -58.28 | 0.1 | air |  |
| 13 | 32.66 | 5.13 | 1.7495 / 35.3 | element 8 |
| 14 | 15.09 | 2.99 | 1.497 / 81.6 | element 9 |
| 15 | 437.12 | D3 | air |  |
| 16 | -29.87 | 4.95 | 1.6727 / 32.1 | element 10 |
| 17 | -15.67 | 1.2 | 1.51633 / 64.1 | element 11 |
| 18 | 43.26 | 10 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 1 | 6.76 |  | 0.027 | printed | text, VZO |
| m_2 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 2 | 0.34 |  | 0.0051 | printed | text, VZO |
| fg1 | focal length of the lens group of surfaces 1 to 5 |  | 79.86 | mm | 0.639 | printed | text or table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful value** `m_1` (calculated 6.7279): The table itself gives 6.7279, 0.47% from the
  printed value. The patent rounds its magnifications.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent prints ENP = 27 for the largest entrance pupil, at the strongest magnification.
