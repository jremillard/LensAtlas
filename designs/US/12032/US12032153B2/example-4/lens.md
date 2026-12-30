# Endoscope objective, 5 elements, 1 mm, f/4.59

- lens: US12032153B2/example-4
- source: US12032153B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.59
- half_field_deg: 40.2
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system
and endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/4.59,
with a half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3819 | 1.88815 / 40.76 | element 1 |
| 2 | 1.0411 | 0.9072 | air |  |
| 3 | infinity | 0.9547 | 1.523 / 65.13 |  |
| 4 | infinity | 0.3182 | air |  |
| 5 | 7.1604 | 1.5912 | 1.88815 / 40.76 | element 2 |
| 6 | -2.5519 | 0.0477 | air |  |
| 7 | infinity | 0.0477 | air |  |
| 8 | infinity | 0.8548 | air |  |
| 9 | 4.3737 | 1.4798 | 1.88815 / 40.76 | element 3 |
| 10 | -1.5573 | 0.5569 | 1.97189 / 17.47 | element 4 |
| 11 | infinity | 0.5137 | air |  |
| 12 | 8.8633 | 0.7956 | 1.51825 / 64.14 | element 5 |
| 13 | infinity | 0.0159 | 1.515 / 64 |  |
| 14 | infinity | 0.7956 | 1.6135 / 50.49 |  |
| 15 | infinity | -0.056337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
