# Stereo microscope zoom system, 9 elements

- lens: US7724427B2/table-1
- source: US7724427B2
- example: Table 1
- type: microscope zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope zoom system by Carl Zeiss Microimaging GmbH from the patent "Stereoscopic
microscope with high numerical aperture". It has 9 elements with spherical surfaces only. It is
afocal: parallel light enters and parallel light leaves. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: an entrance pupil diameter of 23 at the strongest magnification.
- Field: not given.
- Image plane: none, the light leaves parallel. The last thickness is the printed distance to the
  next part of the microscope.

| position | angular magnification | a1 | a2 | a3 | a4 |
|---|---|---|---|---|---|
| 1 | 4 | 68.657 | 11.189 | 28.039 | 0.016 |
| 2 | 1 | 39.472 | 40.373 | 12.818 | 15.237 |
| 3 | 0.32 | 2.098 | 77.747 | 3.104 | 24.951 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.83 | 4.5 | 1.53019 / 76.58 | element 1 |
| 2 | -55.83 | 2.3 | 1.58482 / 40.57 | element 2 |
| 3 | infinity | a1 | air |  |
| 4 | -35.2275 | 1.4 | 1.74791 / 44.57 | element 3 |
| 5 | 9.173 | 2.5 | 1.812659 / 25.16 | element 4 |
| 6 | 25.1205 | a2 | air |  |
| 7 | 30.0675 | 1.5 | 1.812659 / 25.16 | element 5 |
| 8 | 15.07 | 1.8 | 1.48914 / 70.23 | element 6 |
| 9 | 18.969 | 2.9 | 1.71616 / 53.61 | element 7 |
| 10 | -44.9896 | 1 | air |  |
| 11 | infinity | a3 | air |  |
| 12 | -47.6566 | 1.3 | 1.62068 / 49.54 | element 8 |
| 13 | 7.944 | 2.9 | 1.62408 / 36.11 | element 9 |
| 14 | 41.8692 | a4 | air | to the next part of the microscope |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 1 | 4 |  | 0.051 | printed | text next to the table |
| m_2 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 2 | 1 |  | 0.051 | printed | text next to the table |
| m_3 | angular magnification: diameter of the entering beam divided by that of the leaving beam | position 3 | 0.32 |  | 0.0051 | printed | text next to the table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful value** `m_1` (calculated 3.9379): The table itself gives 3.9379, 1.55% from the
  printed value. The magnification of 4 is a nominal value.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent gives the entrance pupil a diameter of 23 mm at the strongest magnification. The two
  channels of the stereo microscope are 14.8 mm apart, so each pupil is cut to a circle segment.
