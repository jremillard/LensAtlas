# Zoom lens, 9 elements, 28.9 to 101.34 mm, f/3.94 to 5.85

- lens: US7268811B2/example-1
- source: US7268811B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.34
- f_number: 3.94 to 5.85
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 28.9 to 101.34 mm at f/3.94 to 5.85, with a half field of 36.8
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.94 | 36.8 | 3.2 | 19.43 | 6.88 | 39.945914 |
| 2 | 50.32 | not given | not given | 13.45 | 10.32 | 3.12 | 52.251887 |
| 3 | 101.34 | 5.85 | 12.05 | 32.71 | 2.6 | 0.8 | 64.596114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.954 | 7.56 | 1.696797 / 55.5 | element 1 |
| 2 | -156.182 | 2.1 | 1.84666 / 23.9 | element 2 |
| 3 | 491.197 | d3 | air |  |
| 4 | 186.82 | 1.4 | 1.743198 / 49.3 | element 3 |
| 5 | 14.409 | 5.33 | air |  |
| 6 | -55.736 | 1.1 | 1.712995 / 53.9 | element 4 |
| 7 | 32.14 | 0.12 | air |  |
| 8 | 24.075 | 3.39 | 1.84666 / 23.9 | element 5 |
| 9 | 589.61 | d9 | air |  |
| 10 | infinity | 0.4 | air | stop |
| 11 | 36.407 | 2.41 | 1.696797 / 55.5 | element 6 |
| 12 | -67.562 | 0.41 | air |  |
| 13 | -33.746 | 1 | 1.84666 / 23.9 | element 7 |
| 14 | -259.038 | d14 | air |  |
| 15 | 18.494 | 4.31 | 1.48749 / 70.2 | element 8 |
| 16 | -58.235 | 9.2 | air |  |
| 17 | -26.938 | 1.8 | 1.58306 / 30.2 | element 9 |
| 18 | -46.439 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 4.95456 | 6.51495E-05 | 3.35704E-07 | -6.10368E-10 | 4.11143E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.32 | mm | 0.201 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.34 | mm | 0.405 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
