# Stereo microscope zoom lens, 11 elements

- lens: US6816321B2/table-4
- source: US6816321B2
- example: Table 4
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
- Aperture: an entrance pupil diameter of 22.5 at the strongest magnification.
- Half field: 13.88 degrees at the weakest magnification.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | angular magnification | D1 | D2 | D3 |
|---|---|---|---|---|
| 1 | 5.66 | 44.01 | 5.11 | 48.67 |
| 2 | 0.28 | 5.4 | 86.89 | 5.5 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.76 | 4.39 | 1.497 / 81.6 | element 1 |
| 2 | -42.39 | 2 | 1.744 / 44.8 | element 2 |
| 3 | -478.21 | 0.1 | air |  |
| 4 | 78.22 | 3.37 | 1.497 / 81.6 | element 3 |
| 5 | -104.35 | D1 | air |  |
| 6 | -133.05 | 1.5 | 1.48749 / 70.2 | element 4 |
| 7 | 15.41 | 3.22 | air |  |
| 8 | -26.68 | 1.2 | 1.62041 / 60.3 | element 5 |
| 9 | 15.9 | 2.7 | 1.7847 / 26.3 | element 6 |
| 10 | 79.38 | D2 | air |  |
| 11 | 46.72 | 4.4 | 1.497 / 81.6 | element 7 |
| 12 | -75.42 | 0.1 | air |  |
| 13 | 37.82 | 3.2 | 1.7495 / 35.3 | element 8 |
| 14 | 17.47 | 2.9 | 1.497 / 81.6 | element 9 |
| 15 | -126.8 | D3 | air |  |
| 16 | -32.81 | 1.94 | 1.6727 / 32.1 | element 10 |
| 17 | -16.8 | 1.2 | 1.51633 / 64.1 | element 11 |
| 18 | 47.26 | 10 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 1 | 5.66 |  | 0.0226 | printed | text, VZO |
| m_2 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 2 | 0.28 |  | 0.0051 | printed | text, VZO |
| fg1 | focal length of the lens group of surfaces 1 to 5 |  | 73.48 | mm | 0.588 | printed | text or table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful value** `m_1` (calculated 5.628): The table itself gives 5.628, 0.57% from the printed
  value. The patent rounds its magnifications.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent prints ENP = 22.5 for the largest entrance pupil, at the strongest magnification.
