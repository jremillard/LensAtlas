# Projection zoom lens, 11 elements, 1 to 1.65 mm, f/1.56 to 2.04

- lens: US8270092B2/example-17
- source: US8270092B2
- example: Example 17, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.65
- f_number: 1.56 to 2.04
- half_field_deg: 27.1 to 17.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.65 mm at
f/1.56 to 2.04, with a half field of 27.1 to 17.1 degrees. The table gives 3 positions.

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
  F/1.56 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.56 | 27.1 | 1.177 | 1.225 | 0.121 | 0.021 | 0.007080721 | 156.738 |
| 2 | 1.45 | not given | not given | 0.512 | 0.99 | 0.473 | 0.579 | 0.000786367 | 227.271 |
| 3 | 1.65 | 2.04 | 17.1 | 0.343 | 0.802 | 0.617 | 0.791 | 0.0003598033 | 258.618 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.844 | 0.165 | 1.491 / 57.6 | asphere |
| 2 | -15.965 | 0.588 | air | asphere |
| 3 | -2.611 | 0.07 | 1.5891 / 61.1 |  |
| 4 | 1.639 | d4 | air |  |
| 5 | -33.244 | 0.2 | 1.834 / 37.2 |  |
| 6 | -3.09 | 0.009 | air |  |
| 7 | 1.547 | 0.205 | 1.713 / 53.9 |  |
| 8 | 3.808 | d8 | air |  |
| 9 | 1.542 | 0.214 | 1.6584 / 50.9 |  |
| 10 | infinity | d10 | air |  |
| 11 | -2.636 | 0.044 | 1.8052 / 25.4 |  |
| 12 | 1.308 | 0.106 | air |  |
| 13 | -3.552 | 0.116 | 1.7725 / 49.6 |  |
| 14 | -1.338 | 0.058 | air |  |
| 15 | -0.799 | 0.065 | 1.7552 / 27.5 |  |
| 16 | 2.144 | 0.327 | 1.713 / 53.9 |  |
| 17 | -1.248 | 0.156 | air |  |
| 18 | 11.477 | 0.211 | 1.8052 / 25.4 |  |
| 19 | -2.443 | d19 | air |  |
| 20 | 2.342 | 0.343 | 1.5163 / 64.1 |  |
| 21 | -3.613 | 0.554 | air |  |
| 22 | infinity | 1.03 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -35.4083 | 2.4712E-01 | -7.0551E-02 | -1.1347E-01 | 3.247E-02 | 8.2804E-02 | -5.3824E-02 | 9.8125E-03 |
| 2 | -41.4016 | 2.9634E-01 | -2.3797E-01 | 1.5187E-01 | -1.1817E-01 | -5.3963E-02 | 1.5986E-01 | -6.9953E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 33 |
| f_2 | focal length | position 2 | 1.45 | mm | 0.0058 | printed | Table 33 |
| f_3 | focal length | position 3 | 1.65 | mm | 0.0066 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
