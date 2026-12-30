# Laser scanning lens, 5 elements, 700 mm, f/31.5

- lens: US6850350B2/table-10
- source: US6850350B2
- example: Table 10, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 700
- f_number: 31.5
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Optical scanner". It has 5
elements with spherical surfaces only. The focal length is 700 mm at f/31.5, with a half field of
22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.59152 | 8.413322 | 1.71736 / 29.5 | element 1 |
| 2 | -43.61373 | 3 | 1.7 / 48.1 | element 2 |
| 3 | -1057.81883 | 18.762723 | air |  |
| 4 | -428.70762 | 20 | 1.72 / 46 | element 3 |
| 5 | -52.07674 | 4.323955 | 1.74 / 28.3 | element 4 |
| 6 | -203.20428 | 0.5 | air |  |
| 7 | 26100.37502 | 10 | 1.63854 / 55.4 | element 5 |
| 8 | -207.43205 | 858.048735 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 700 | mm | 2.8 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The lens is made for a laser of 635 nm (625 to 645 nm). The table has indexes for the d line, and
  the focal length follows from them.
- The light comes from a turning mirror in front of surface 1. The scan covers 45 degrees in all.
- Stop: the turning mirror in front of surface 1. The patent does not print its distance. The scan
  covers 45 degrees in all.
