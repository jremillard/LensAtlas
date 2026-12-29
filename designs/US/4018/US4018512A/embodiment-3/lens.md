# Camera lens, 8 elements, 1 mm, f/1.9

- lens: US4018512A/embodiment-3
- source: US4018512A
- example: Third embodiment (Table IV), in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56372 | 0.05 | 1.5163 / 64 | element 1 |
| 2 | 0.70947 | 0.7 | air |  |
| 3 | 0.90123 | 0.15 | 1.7883 / 47.4 | element 2 |
| 4 | -2.34687 | 0.18 | air |  |
| 5 | -0.60074 | 0.11 | 1.7234 / 38 | element 3 |
| 6 | -0.34965 | 0.03 | 1.6513 / 38.3 | element 4 |
| 7 | 1.11123 | 0.06 | air |  |
| 8 | -2.76778 | 0.03 | 1.699 / 30.1 | element 5 |
| 9 | 1.03189 | 0.13 | 1.6968 / 55.6 | element 6 |
| 10 | -0.82624 | 0.01 | air |  |
| 11 | -3.08452 | 0.08 | 1.6204 / 60.3 | element 7 |
| 12 | -1.01389 | 0.01 | air |  |
| 13 | infinity | 0.06 | 1.6204 / 60.3 | element 8 |
| 14 | -1.8943 | 1.069762 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Third embodiment (Table IV) in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.07 | mm | 0.00428 | printed | lens table of Third embodiment (Table IV) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
