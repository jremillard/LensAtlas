# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.61 to 1.82

- lens: US8270092B2/example-8
- source: US8270092B2
- example: Example 8, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.61 to 1.82
- half_field_deg: 31.6 to 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.61 to 1.82, with a half field of 31.6 to 20.7 degrees. The table gives 3 positions.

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
  F/1.61 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.61 | 31.6 | 1.263 | 1.764 | 0.208 | 0.026 | 0.01107153 | 94.435 |
| 2 | 1.42 | not given | not given | 0.644 | 1.196 | 0.876 | 0.54 | 0.01066124 | 134.245 |
| 3 | 1.6 | 1.82 | 20.7 | 0.511 | 0.889 | 1.084 | 0.771 | 0.01104682 | 151.302 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.189 | 0.239 | 1.491 / 57.6 | asphere |
| 2 | -7.999 | 0.624 | air | asphere |
| 3 | -3.033 | 0.075 | 1.7725 / 49.6 |  |
| 4 | 2.02 | d4 | air |  |
| 5 | -12.714 | 0.217 | 1.834 / 37.2 |  |
| 6 | -3.517 | 0.005 | air |  |
| 7 | 2.497 | 0.246 | 1.7995 / 42.2 |  |
| 8 | 14.047 | d8 | air |  |
| 9 | 2.63 | 0.235 | 1.6385 / 55.4 |  |
| 10 | -9.892 | d10 | air |  |
| 11 | -2.645 | 0.052 | 1.8052 / 25.4 |  |
| 12 | 2.055 | 0.07 | air |  |
| 13 | -18.759 | 0.149 | 1.7995 / 42.2 |  |
| 14 | -1.737 | 0.082 | air |  |
| 15 | -0.931 | 0.079 | 1.8052 / 25.4 |  |
| 16 | 4.073 | 0.357 | 1.6204 / 60.3 |  |
| 17 | -1.434 | 0.01 | air |  |
| 18 | 18.073 | 0.336 | 1.7552 / 27.5 |  |
| 19 | -1.877 | d19 | air |  |
| 20 | 3.898 | 0.308 | 1.6031 / 60.6 |  |
| 21 | -5.161 | 0.835 | air |  |
| 22 | infinity | 1.241 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.4435 | 8.696E-02 | 2.6037E-02 | -5.3858E-02 | -2.7447E-03 | 2.0862E-02 | -2.7054E-03 | -1.2015E-03 |
| 2 | -74.279 | 9.1219E-02 | 4.867E-02 | -9.3562E-02 | -1.8541E-02 | 5.4274E-02 | -6.3744E-03 | -6.5984E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 15 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 15 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
