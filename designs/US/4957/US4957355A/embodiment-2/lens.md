# Wide-angle lens, 14 elements, 20.537 mm, f/2.89

- lens: US4957355A/embodiment-2
- source: US4957355A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.537
- f_number: 2.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 14 elements
and one aspheric surface. The focal length is 20.537 mm at f/2.89, with a half field of 47.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.684 | 5.35 | 1.48749 / 70.24 | element 1 |
| 2 | 134.136 | 0.1 | air |  |
| 3 | 25.122 | 1.5 | 1.79504 / 28.61 | element 2 |
| 4 | 10.858 | 5.35 | air |  |
| 5 | 38.293 | 1.3 | 1.67025 / 57.58 | element 3 |
| 6 | 12.48 | 3.2 | air |  |
| 7 | 251.347 | 2.15 | 1.80458 / 25.49 | element 4 |
| 8 | -100.595 | 0.55 | air |  |
| 9 | -375.019 | 1.4 | 1.7481 / 52.28 | element 5 |
| 10 | 13.494 | 5.35 | 1.6727 / 32.16 | element 6 |
| 11 | -51.75 | 0.1 | air |  |
| 12 | 40.944 | 3.5 | 1.6727 / 32.16 | element 7 |
| 13 | 606.477 | 1.1 | air |  |
| 14 | -26.965 | 3.4 | 1.59507 / 35.51 | element 8 |
| 15 | -15.776 | 2.7 | air |  |
| 16 | -37.264 | 3.75 | 1.78797 / 47.53 | element 9 |
| 17 | -16.451 | 1.2 | 1.7847 / 26.07 | element 10 |
| 18 | 98.285 | 1.05 | air |  |
| 19 | 174.298 | 3.2 | 1.50137 / 56.46 | element 11 |
| 20 | -19.483 | 3.377 | air |  |
| 21 | -80.075 | 1.8 | 1.49108 / 57.57 | element 12, asphere |
| 22 | -80.074 | 1.255 | air |  |
| 23 | -73.455 | 6 | 1.6968 / 55.61 | element 13 |
| 24 | -14.371 | 1.6 | 1.71736 / 29.48 | element 14 |
| 25 | -26.293 | 38.596809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -2.279E-05 | 2.28E-09 | -1.096E-09 | 6.201E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.537 | mm | 0.0821 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.596 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 20 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
