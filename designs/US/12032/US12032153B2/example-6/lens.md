# Endoscope objective, 6 elements, 1 mm, f/3.66

- lens: US12032153B2/example-6
- source: US12032153B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.66
- half_field_deg: 40.05
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system
and endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.66,
with a half field of 40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3946 | 1.88815 / 40.76 | element 1 |
| 2 | 1.0615 | 1.1566 | air |  |
| 3 | 4.7357 | 0.8344 | 1.85504 / 23.78 | element 2 |
| 4 | infinity | 0.0395 | air |  |
| 5 | infinity | 0.4736 | 1.49557 / 75 |  |
| 6 | infinity | 0.0395 | air |  |
| 7 | infinity | 0.7893 | 1.88815 / 40.76 | element 3 |
| 8 | -2.5233 | 0.0474 | air |  |
| 9 | infinity | 0.0474 | air |  |
| 10 | infinity | 0.5525 | air |  |
| 11 | 3.9748 | 1.0261 | 1.88815 / 40.76 | element 4 |
| 12 | -1.7531 | 0.4736 | 1.97189 / 17.47 | element 5 |
| 13 | infinity | 0.0789 | air |  |
| 14 | infinity | 0.7104 | 1.75844 / 52.32 | element 6 |
| 15 | -6.086 | 0.3092 | air |  |
| 16 | infinity | 0.7893 | 1.51825 / 64.14 |  |
| 17 | infinity | 0.0158 | 1.515 / 64 |  |
| 18 | infinity | 0.5525 | 1.507 / 63.26 |  |
| 19 | infinity | -0.033304 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
