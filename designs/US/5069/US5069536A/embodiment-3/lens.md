# Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7

- lens: US5069536A/embodiment-3
- source: US5069536A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 3.8 to 6.7
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Company, Ltd. from the patent "Zoom lens system". It has 9 elements
and one aspheric surface. The focal length is 35 to 70 mm at f/3.8 to 6.7, with a half field of 31.7
to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 35 | 3.8 | 31.7 | 3.28 | 14.578 | 5.901403 |
| 2 | 50 | not given | not given | 11.399 | 6.459 | 20.950678 |
| 3 | 70 | 6.7 | 17.15 | 17.323 | 0.535 | 40.712407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.366 | 1.7 | 1.80518 / 25.43 | element 1 |
| 2 | 16.15 | 3.5 | 1.72916 / 54.68 | element 2 |
| 3 | 23.006 | d3 | air |  |
| 4 | -26.903 | 1.03 | 1.58362 / 30.37 | element 3 |
| 5 | 94.583 | 0.26 | air |  |
| 6 | 34.807 | 2 | 1.80518 / 25.43 | element 4 |
| 7 | -118.996 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 2301.331 | 1.76 | 1.49216 / 57.5 | element 5 |
| 10 | -17.075 | 1.48 | air | asphere |
| 11 | -12.348 | 1.04 | 1.64769 / 33.8 | element 6 |
| 12 | 70.782 | 1.06 | air |  |
| 13 | 177.846 | 3.4 | 1.6779 / 55.33 | element 7 |
| 14 | -12.263 | d14 | air |  |
| 15 | -25.653 | 3.02 | 1.5927 / 35.29 | element 8 |
| 16 | -17.85 | 3 | air |  |
| 17 | -18.675 | 1.48 | 1.72916 / 54.68 | element 9 |
| 18 | -10985.969 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.0932E-04 | 7.259E-07 | 6.7912E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
