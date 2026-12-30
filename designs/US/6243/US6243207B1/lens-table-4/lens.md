# Camera lens, 5 elements, 46.121 mm

- lens: US6243207B1/lens-table-4
- source: US6243207B1
- example: Lens table 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.121
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Display apparatus". It has 5 elements with
spherical surfaces only. The focal length is 46.121 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 35 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.57582 | 18.673001 | 1.573581 / 62.9774 | element 1 |
| 2 | -45.49569 | 3 | 1.751542 / 31.3301 | element 2 |
| 3 | 239.93171 | 0.1 | air |  |
| 4 | 43.29904 | 10.852289 | 1.598668 / 61.4503 | element 3 |
| 5 | 192.70107 | 17.389232 | air |  |
| 6 | 34.67545 | 9.794774 | 1.62 / 60.3 | element 4 |
| 7 | -197.44785 | 9.494566 | air |  |
| 8 | -32.76053 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 82.51277 | 2.714749 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.121 | mm | 0.184 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
