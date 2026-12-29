# Converter lens, 9 elements, 1 mm, f/3.2

- lens: US6577451B2/table-1
- source: US6577451B2
- example: Table 1, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.2
- half_field_deg: 13.1
- wavelength_um: 0.5461
- reading: program

## Description

A converter lens by Fuji Photo Optical Co., Ltd. from the patent "Rear conversion lens". It has 9
elements with spherical surfaces only. The focal length is 1 mm at f/3.2, with a half field of 13.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.42343 | 0.07107 | 1.77621 / 49.6 | element 1 |
| 2 | 3.85964 | 0.0016 | air |  |
| 3 | 0.30558 | 0.054 | 1.49845 / 81.6 | element 2 |
| 4 | 0.94549 | 0.00973 | air |  |
| 5 | 2.15041 | 0.02033 | 1.69416 / 31.2 | element 3 |
| 6 | 0.23598 | 0.02393 | air |  |
| 7 | 0.42167 | 0.03333 | 1.49845 / 81.6 | element 4 |
| 8 | 1.928 | 0.03327 | air |  |
| 9 | -7.90178 | 0.012 | 1.6738 / 57.2 | element 5 |
| 10 | 0.1667 | 0 | air |  |
| 11 | 0.1667 | 0.02667 | 1.83932 / 37.2 | element 6 |
| 12 | 0.27822 | 0.25294 | air |  |
| 13 | 0.80694 | 0.04 | 1.56433 / 45.3 | element 7 |
| 14 | -0.49884 | 0.03713 | air |  |
| 15 | -0.22037 | 0.01333 | 1.72538 / 34.7 | element 8 |
| 16 | -2.21253 | 0.0032 | air |  |
| 17 | -1.32331 | 0.06347 | 1.77621 / 49.6 | element 9 |
| 18 | -0.25914 | 0.513965 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
