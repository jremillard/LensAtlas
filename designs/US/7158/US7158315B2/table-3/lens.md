# Zoom lens, 17 elements, 71.4 to 294 mm, f/4 to 5.87

- lens: US7158315B2/table-3
- source: US7158315B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4 to 5.87
- half_field_deg: 17.02 to 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4 to 5.87, with a half field of
17.02 to 4.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4 | 17.015 | 1.5 | 29.37034 | 13.27877 | 40.000016 |
| 2 | 134.9 | 4.4 | 8.75 | 34.04735 | 18.20055 | 12.96969 | 47.68717 |
| 3 | 294 | 5.87 | 4.085 | 50.1931 | 1 | 12.95602 | 74.998472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14220.551 | 2.7079 | 1.51633 / 64.14 | element 1 |
| 2 | -321.5792 | 15.80731 | air |  |
| 3 | 69.9601 | 1.8 | 1.800999 / 34.97 | element 2 |
| 4 | 46.3766 | 0.2 | air |  |
| 5 | 45.9671 | 11.3706 | 1.496999 / 81.54 | element 3 |
| 6 | -419.6274 | d6 | air |  |
| 7 | -579.1168 | 1.4 | 1.804 / 46.57 | element 4 |
| 8 | 63.8363 | 3.4452 | air |  |
| 9 | -52.7313 | 1.4 | 1.743198 / 49.34 | element 5 |
| 10 | 48.3987 | 4.2542 | 1.84666 / 23.78 | element 6 |
| 11 | -107.9428 | 0.8861 | air |  |
| 12 | -61.0721 | 1.4 | 1.804 / 46.57 | element 7 |
| 13 | -623.8156 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 166.9626 | 3.9296 | 1.639999 / 60.08 | element 8 |
| 16 | -58.2127 | 0.2 | air |  |
| 17 | 57.0867 | 5.4967 | 1.496999 / 81.54 | element 9 |
| 18 | -46.6872 | 1.4 | 1.800999 / 34.97 | element 10 |
| 19 | 1396.9076 | 0.2 | air |  |
| 20 | 34.3256 | 3.4395 | 1.58913 / 61.13 | element 11 |
| 21 | 91.8543 | d21 | air |  |
| 22 | 203.1166 | 1.4 | 1.84666 / 23.78 | element 12 |
| 23 | 40.7958 | 3.2583 | 1.522494 / 59.84 | element 13 |
| 24 | -258.7153 | 7.3113 | air |  |
| 25 | 302.9723 | 3.0588 | 1.740769 / 27.79 | element 14 |
| 26 | -35.3253 | 0.2 | air |  |
| 27 | -36.4959 | 1.4 | 1.804 / 46.57 | element 15 |
| 28 | 40.5142 | 4.903 | air |  |
| 29 | 51.7471 | 3.3861 | 1.647689 / 33.79 | element 16 |
| 30 | -82.2838 | 9.1961 | air |  |
| 31 | -22.3825 | 1.4 | 1.804 / 46.57 | element 17 |
| 32 | -41.2791 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
