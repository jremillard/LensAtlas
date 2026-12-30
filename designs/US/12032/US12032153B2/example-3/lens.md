# Endoscope objective, 5 elements, 1 mm, f/4.7

- lens: US12032153B2/example-3
- source: US12032153B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.7
- half_field_deg: 40.2
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system
and endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/4.7,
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
| 1 | infinity | 0.3765 | 1.88815 / 40.76 | element 1 |
| 2 | 1.1332 | 0.8964 | air |  |
| 3 | infinity | 1.2549 | 1.523 / 65.13 |  |
| 4 | infinity | 0.3137 | air |  |
| 5 | infinity | 1.5686 | 1.88815 / 40.76 | element 2 |
| 6 | -2.3611 | 0.0471 | air |  |
| 7 | infinity | 0.0471 | air |  |
| 8 | infinity | 1.2489 | air |  |
| 9 | 5.8209 | 1.4588 | 1.88815 / 40.76 | element 3 |
| 10 | -1.9255 | 0.549 | 1.97189 / 17.47 | element 4 |
| 11 | infinity | 0.7792 | air |  |
| 12 | 2.5596 | 1.1765 | 1.51825 / 64.14 | element 5 |
| 13 | infinity | 0.0157 | 1.515 / 64 |  |
| 14 | infinity | 0.7843 | 1.6135 / 50.49 |  |
| 15 | infinity | -0.062836 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
