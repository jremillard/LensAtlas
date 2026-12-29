# Zoom lens, 2 elements, 24 to 32 mm, f/9.6 to 11.04

- lens: US5745303A/table-iii
- source: US5745303A
- example: Table III, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24 to 32
- f_number: 9.6 to 11.04
- half_field_deg: 42.05 to 34.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements
and 2 aspheric surfaces. The focal length is 24 to 32 mm at f/9.6 to 11.04, with a half field of
42.05 to 34.05 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 24 | 9.6 | 42.05 | 5.648 | 22.260108 |
| 2 | 32 | 11.04 | 34.05 | 1.5 | 26.435054 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.264 | 1.5 | 1.5384 / 40.3 | element 1 |
| 2 | 10.931 | d2 | air |  |
| 3 | 5.121 | 5.049 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 12.494 | d4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A0 |
|---|---|---|
| 3 | -1.32359 | 1.9527E-01 |
| 4 | -25.9631 | 8.004E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Table III in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.27 | mm | 0.0891 | printed | lens table of Table III in text.md |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | lens table of Table III in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.44 | mm | 0.106 | printed | lens table of Table III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
