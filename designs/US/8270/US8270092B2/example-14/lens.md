# Projection zoom lens, 12 elements, 1 to 1.66 mm, f/1.7 to 2.1

- lens: US8270092B2/example-14
- source: US8270092B2
- example: Example 14, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.66
- f_number: 1.7 to 2.1
- half_field_deg: 33.7 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 12 elements with 2 aspheric surfaces. The focal length is 1 to 1.66 mm at
f/1.7 to 2.1, with a half field of 33.7 to 21.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d20 | d24 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 33.7 | 1.541 | 1.427 | 0.261 | 0.034 | -0.0009737933 | 93.373 |
| 2 | 1.4 | not given | not given | 0.902 | 0.799 | 0.91 | 0.646 | -0.001098321 | 130.704 |
| 3 | 1.66 | 2.1 | 21.7 | 0.689 | 0.29 | 1.249 | 1.027 | -0.001243937 | 155.057 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.086 | 0.235 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.651 | air | asphere |
| 3 | -3.608 | 0.087 | 1.6127 / 58.7 |  |
| 4 | 1.783 | d4 | air |  |
| 5 | -1395.293 | 0.189 | 1.834 / 37.2 |  |
| 6 | -4.704 | 0.018 | air |  |
| 7 | 2.208 | 0.198 | 1.834 / 37.2 |  |
| 8 | 5.716 | d8 | air |  |
| 9 | 2.473 | 0.198 | 1.4875 / 70.2 |  |
| 10 | -17.278 | d10 | air |  |
| 11 | -3.337 | 0.057 | 1.7174 / 29.5 |  |
| 12 | 1.177 | 0.204 | 1.6031 / 60.6 |  |
| 13 | 2.547 | 0.062 | air |  |
| 14 | 21.938 | 0.179 | 1.67 / 47.2 |  |
| 15 | -1.985 | 0.095 | air |  |
| 16 | -1.072 | 0.068 | 1.8467 / 23.8 |  |
| 17 | 3.278 | 0.394 | 1.6204 / 60.3 |  |
| 18 | -1.585 | 0.038 | air |  |
| 19 | 13.382 | 0.317 | 1.8467 / 23.8 |  |
| 20 | -2.338 | d20 | air |  |
| 21 | 3.71 | 0.29 | 1.6031 / 60.6 |  |
| 22 | -6.297 | 0.716 | air |  |
| 23 | infinity | 1.507 | 1.5163 / 64.1 | plane plate |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.5711 | 1.943E-01 | 2.7224E-01 | -8.0311E-01 | 6.9534E-01 | -2.057E-01 | -4.9217E-02 | 1.9899E-02 | 2.7586E-02 | -6.714E-03 | -1.024E-02 | 4.326E-03 | -3.23E-05 | -1.08E-05 | 4.578E-06 | 9.842E-06 |
| 2 | 0 | 2.4642E-01 | -7.415E-02 | 1.0135E-01 | -3.8202E-01 | 2.2104E-01 | 1.3004E-01 | -6.9417E-02 | -4.4853E-02 | -3.032E-02 | 5.251E-02 | -1.265E-02 | -8.46E-06 | -1.12E-05 | -8.254E-06 | -6.193E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 27 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 27 |
| f_3 | focal length | position 3 | 1.66 | mm | 0.00664 | printed | Table 27 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
