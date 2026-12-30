# Endoscope objective, 9 elements, 1 mm

- lens: US9182585B2/lens-table-7
- source: US9182585B2
- example: Lens table 7, in text.md
- type: endoscope objective
- elements: 9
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

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 9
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
| 1 | infinity | 0.6623 | 1.883 / 40.76 | element 1 |
| 2 | 1.9404 | 0.7629 | air |  |
| 3 | infinity | 0.0497 | air |  |
| 4 | infinity | 0.9935 | 1.518 / 75 |  |
| 5 | infinity | 0.1714 | air |  |
| 6 | -5.68 | 0.3893 | 1.883 / 40.76 | element 2 |
| 7 | 3.4284 | 0.3104 | air |  |
| 8 | 94.611 | 0.7739 | 1.92286 / 18.9 | element 3 |
| 9 | -3.7903 | 0.6623 | air |  |
| 10 | -7.1402 | 0.4967 | 1.883 / 40.76 | element 4 |
| 11 | -8.2872 | 1.5233 | air |  |
| 12 | infinity | 0.0497 | air |  |
| 13 | -63.3015 | 0.8867 | 1.92286 / 18.9 | element 5 |
| 14 | -2.8981 | 0.4139 | 2.0033 / 28.27 | element 6 |
| 15 | 8.3149 | 0.0331 | air |  |
| 16 | infinity | 0.0497 | air |  |
| 17 | infinity | 0.7858 | 1.48749 / 70.23 | element 7 |
| 18 | -2.3952 | 0.0828 | air |  |
| 19 | 3.6431 | 1.2605 | 1.48749 / 70.23 | element 8 |
| 20 | -1.889 | 0.4967 | 1.92286 / 18.9 | element 9 |
| 21 | -2.9467 | 0.7933 | air |  |
| 22 | infinity | 0.0497 | air |  |
| 23 | infinity | 0.0546 | 1.53 / 56 |  |
| 24 | infinity | 5.9741 | 1.72916 / 54.68 |  |
| 25 | infinity | 0.0166 | 1.51 / 64 |  |
| 26 | infinity | 0.8279 | 1.61062 / 50.49 |  |
| 27 | infinity | 0.3312 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
