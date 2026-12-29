# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8

- lens: US5327290A/example-9
- source: US5327290A
- example: Example 9, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 12.829 | 10.622667 |
| 2 | 58.5 | 5.4 | not given | 7.533 | 28.224579 |
| 3 | 86.6 | 8 | not given | 4 | 54.07985 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.908 | 2.5 | 1.683 / 31.52 | element 1, asphere |
| 2 | 26.433 | 5.5 | air | asphere |
| 3 | 56.679 | 4.492 | 1.51728 / 69.68 | element 2 |
| 4 | -13.112 | d4 | air | asphere |
| 5 | -40.106 | 4 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -34.29 | 6 | air |  |
| 7 | -11.52 | 1.044 | 1.7495 / 50 | element 4 |
| 8 | -36.299 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.05422 | -1.3691E-04 | -2.3575E-07 | -5.3927E-09 | 2.4048E-10 | -3.6885E-12 |
| 2 | -0.0003 | -6.1808E-05 | 2.7904E-07 | 3.548E-09 | 1.716E-11 | 5.7399E-14 |
| 4 | 0.122 | 2.6858E-05 | 1.0706E-07 | 5.2652E-10 | 1.2697E-12 | -9.1989E-15 |
| 5 | -0.02141 | 5.1098E-05 | -3.5822E-08 | 5.5418E-09 | -2.7229E-11 | -1.3648E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
