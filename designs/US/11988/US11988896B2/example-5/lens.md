# Camera lens, 7 elements, 6.083 mm

- lens: US11988896B2/example-5
- source: US11988896B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.083
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.083 mm.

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
| 1 | 2.33815 | 0.974522 | 1.5459 / 56.11 | element 1 |
| 2 | 9.04954 | 0.04 | air |  |
| 3 | 6.73902 | 0.3 | 1.6776 / 19.25 | element 2 |
| 4 | 3.83116 | 0.414899 | air |  |
| 5 | 26.9658 | 0.357568 | 1.5704 / 37.36 | element 3 |
| 6 | 257.243 | 0.327213 | air |  |
| 7 | 36.3661 | 0.319 | 1.6776 / 19.25 | element 4 |
| 8 | 17.2543 | 0.544789 | air |  |
| 9 | 11.3895 | 0.483831 | 1.5704 / 37.36 | element 5 |
| 10 | 6.38177 | 0.323176 | air |  |
| 11 | 2.59335 | 0.729815 | 1.5361 / 55.66 | element 6 |
| 12 | 20.2977 | 0.814997 | air |  |
| 13 | -25.5797 | 0.5 | 1.5361 / 55.66 | element 7 |
| 14 | 2.80181 | 0.339027 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.521157 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08291 | mm | 0.0243 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
