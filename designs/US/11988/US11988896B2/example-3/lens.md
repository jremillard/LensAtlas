# Camera lens, 7 elements, 6.157 mm

- lens: US11988896B2/example-3
- source: US11988896B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.157
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.157 mm.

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
| 1 | 2.3083 | 0.926279 | 1.5459 / 56.11 | element 1 |
| 2 | 9.37212 | 0.104074 | air |  |
| 3 | 6.871 | 0.27 | 1.6776 / 19.25 | element 2 |
| 4 | 3.86852 | 0.363672 | air |  |
| 5 | 37.6246 | 0.345239 | 1.6187 / 25.95 | element 3 |
| 6 | -99.401 | 0.280264 | air |  |
| 7 | 37.8645 | 0.28 | 1.6776 / 19.25 | element 4 |
| 8 | 15.8814 | 0.730272 | air |  |
| 9 | 10.8498 | 0.418965 | 1.5704 / 37.36 | element 5 |
| 10 | 6.30204 | 0.390733 | air |  |
| 11 | 2.75753 | 0.826713 | 1.5459 / 56.11 | element 6 |
| 12 | 18.53 | 0.760994 | air |  |
| 13 | -14.6467 | 0.49 | 1.5459 / 56.11 | element 7 |
| 14 | 3.14982 | 0.339027 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.463769 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.15697 | mm | 0.0246 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
