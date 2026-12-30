# Zoom lens, 8 elements, 36 to 68 mm, f/3.5

- lens: US4579428A/example-2
- source: US4579428A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5
- half_field_deg: 31.9 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/3.5, with a half field of 31.9 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31.9 | 38.962 | 44.21525 |
| 2 | 49.477 | 3.5 | 23.6 | 16.732 | 53.03568 |
| 3 | 68 | 3.5 | 17.5 | 0.557 | 65.15851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.394 | 2.2 | 1.7495 / 35 | element 1 |
| 2 | 25.901 | 8.01 | air |  |
| 3 | 305.774 | 2.5 | 1.6968 / 55.5 | element 2 |
| 4 | 40.949 | 3.66 | air |  |
| 5 | 36.35 | 3.85 | 1.76182 / 26.6 | element 3 |
| 6 | 98.974 | d6 | air |  |
| 7 | 41.399 | 4.45 | 1.6968 / 55.5 | element 4 |
| 8 | -82.687 | 1.1 | 1.72825 / 28.3 | element 5 |
| 9 | -143.791 | 0.2 | air |  |
| 10 | 25.646 | 3.97 | 1.6779 / 55.5 | element 6 |
| 11 | 87.287 | 4.46 | air |  |
| 12 | -86.306 | 3.43 | 1.74 / 28.2 | element 7 |
| 13 | 20.136 | 6.19 | air |  |
| 14 | 172.589 | 4.35 | 1.53172 / 48.8 | element 8 |
| 15 | -28.518 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 49.477 | mm | 0.198 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claim prints the thickness of the last element as 4.43 instead of 4.35; with 4.35 all focal
  lengths are exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
