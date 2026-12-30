# Endoscope objective, 8 elements, 1 mm

- lens: US9182585B2/lens-table-8
- source: US9182585B2
- example: Lens table 8, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.609 | 1.883 / 40.76 | element 1 |
| 2 | 1.7677 | 1.1244 | air |  |
| 3 | infinity | 0.0459 | air |  |
| 4 | infinity | 1.1218 | air |  |
| 5 | -6.7859 | 0.4546 | 1.883 / 40.76 | element 2 |
| 6 | 3.4679 | 0.3788 | air |  |
| 7 | -34.9131 | 0.7425 | 1.92286 / 18.9 | element 3 |
| 8 | -3.0411 | 0.6829 | air |  |
| 9 | -108.8804 | 0.7184 | 1.51633 / 64.14 | element 4 |
| 10 | infinity | 0.9804 | air |  |
| 11 | infinity | 0.1515 | air |  |
| 12 | -10.7619 | 0.894 | 1.53172 / 48.84 | element 5 |
| 13 | -1.697 | 0.3788 | 2.0033 / 28.27 | element 6 |
| 14 | -2.2508 | 0.0758 | air |  |
| 15 | 5.4666 | 0.9092 | 1.48749 / 70.23 | element 7 |
| 16 | -2.1303 | 0.4546 | 1.92286 / 18.9 | element 8 |
| 17 | -3.6797 | 0.2995 | air |  |
| 18 | infinity | 0.9983 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.2678 | air |  |
| 20 | infinity | 0.0399 | air |  |
| 21 | infinity | 2.3161 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.4975 | 1.61062 / 50.49 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
