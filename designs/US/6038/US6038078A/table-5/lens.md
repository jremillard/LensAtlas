# Projection lens, 10 elements, 1 mm, f/1

- lens: US6038078A/table-5
- source: US6038078A
- example: Table 5, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7173 | 0.0241 | 1.7153 / 29.2 | element 1 |
| 2 | 0.4152 | 0.0819 | 1.497 / 81.5 | element 2 |
| 3 | 3.3813 | 0.0011 | air |  |
| 4 | 0.3881 | 0.0766 | 1.6985 / 56.6 | element 3 |
| 5 | 1.6749 | 0.2108 | air |  |
| 6 | -17.3998 | 0.0149 | 1.49 / 56.9 | element 4 |
| 7 | 0.1875 | 0.0932 | air |  |
| 8 | 0.248 | 0.0353 | 1.711 / 39.8 | element 5 |
| 9 | 0.8995 | 0.0174 | air |  |
| 10 | 1.2516 | 0.013 | 1.7486 / 33.1 | element 6 |
| 11 | 0.2376 | 0.0962 | air |  |
| 12 | -0.2148 | 0.0167 | 1.6156 / 47.9 | element 7 |
| 13 | 0.3189 | 0.0835 | 1.6204 / 60.3 | element 8 |
| 14 | -0.3962 | 0.0011 | air |  |
| 15 | 1.4757 | 0.0663 | 1.497 / 81.5 | element 9 |
| 16 | -0.359 | 0.0766 | air |  |
| 17 | 0.5152 | 0.0431 | 1.56 / 43.7 | element 10 |
| 18 | 14.8678 | 0.1448 | air |  |
| 19 | infinity | 0.223 | 1.5163 / 64.1 |  |
| 20 | infinity | -0.000213 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- F-number: the patent names the range 1.8 to 2.0 for all its embodiments, not next to the table.
