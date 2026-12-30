# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.54 to 1.96

- lens: US8270092B2/example-5
- source: US8270092B2
- example: Example 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.54 to 1.96
- half_field_deg: 29.9 to 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.54 to 1.96, with a half field of 29.9 to 19.3 degrees. The table gives 3 positions.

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
  F/1.54 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.54 | 29.9 | 1.197 | 1.592 | 0.157 | 0.026 | 0.0105698 | 95.65 |
| 2 | 1.42 | not given | not given | 0.622 | 0.973 | 0.91 | 0.467 | 0.01075304 | 95.65 |
| 3 | 1.6 | 1.96 | 19.3 | 0.494 | 0.674 | 1.173 | 0.632 | 0.01041735 | 95.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.385 | 0.238 | 1.491 / 57.6 | asphere |
| 2 | 5.515 | 0.745 | air | asphere |
| 3 | -2.658 | 0.075 | 1.6779 / 55.3 |  |
| 4 | 1.899 | d4 | air |  |
| 5 | -23.936 | 0.195 | 1.834 / 37.2 |  |
| 6 | -3.685 | 0.005 | air |  |
| 7 | 2.424 | 0.255 | 1.7725 / 49.6 |  |
| 8 | 35.597 | d8 | air |  |
| 9 | 2.377 | 0.242 | 1.4875 / 70.2 |  |
| 10 | -7.234 | d10 | air |  |
| 11 | -2.733 | 0.052 | 1.8467 / 23.8 |  |
| 12 | 1.909 | 0.072 | air |  |
| 13 | -20.328 | 0.156 | 1.6516 / 58.5 |  |
| 14 | -1.563 | 0.088 | air |  |
| 15 | -0.851 | 0.078 | 1.7215 / 29.2 |  |
| 16 | 3.17 | 0.409 | 1.6779 / 55.3 |  |
| 17 | -1.322 | 0.01 | air |  |
| 18 | 9.612 | 0.289 | 1.7552 / 27.5 |  |
| 19 | -2.593 | d19 | air |  |
| 20 | 3.635 | 0.308 | 1.6779 / 55.3 |  |
| 21 | -5.021 | 0.69 | air |  |
| 22 | infinity | 1.237 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.4435 | 6.2832E-02 | 3.2251E-02 | -4.8965E-02 | -6.6481E-03 | 2.1615E-02 | 2.5003E-04 | -2.7944E-03 |
| 2 | -74.279 | 9.0797E-02 | 4.6267E-02 | -1.1055E-01 | -1.3868E-02 | 6.4494E-02 | -5.2814E-03 | -1.1319E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 9 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
