# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.63 to 1.9

- lens: US8270092B2/example-7
- source: US8270092B2
- example: Example 7, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.63 to 1.9
- half_field_deg: 29.7 to 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.63 to 1.9, with a half field of 29.7 to 19.3 degrees. The table gives 3 positions.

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
  F/1.63 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 29.7 | 1.223 | 1.398 | 0.107 | 0.026 | 0.0102511 | 93.462 |
| 2 | 1.42 | not given | not given | 0.61 | 0.982 | 0.613 | 0.543 | 0.01091548 | 132.9 |
| 3 | 1.6 | 1.9 | 19.3 | 0.466 | 0.737 | 0.793 | 0.75 | 0.010907 | 149.805 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.313 | 0.249 | 1.491 / 57.6 | asphere |
| 2 | -2.91 | 0.265 | air | asphere |
| 3 | -2.61 | 0.078 | 1.713 / 53.9 |  |
| 4 | 1.726 | d4 | air |  |
| 5 | 34.419 | 0.267 | 1.7995 / 42.2 |  |
| 6 | -3.845 | 0.01 | air |  |
| 7 | 2.153 | 0.23 | 1.7995 / 42.2 |  |
| 8 | 10.225 | d8 | air |  |
| 9 | 2.026 | 0.207 | 1.6385 / 55.4 |  |
| 10 | -23.185 | d10 | air |  |
| 11 | -4.276 | 0.052 | 1.8052 / 25.4 |  |
| 12 | 1.56 | 0.076 | air |  |
| 13 | -9.979 | 0.118 | 1.7995 / 42.2 |  |
| 14 | -1.933 | 0.076 | air |  |
| 15 | -0.906 | 0.078 | 1.8052 / 25.4 |  |
| 16 | 2.411 | 0.336 | 1.6204 / 60.3 |  |
| 17 | -1.278 | 0.171 | air |  |
| 18 | 10.255 | 0.28 | 1.7552 / 27.5 |  |
| 19 | -2.123 | d19 | air |  |
| 20 | 3.466 | 0.253 | 1.6516 / 58.5 |  |
| 21 | -5.305 | 0.637 | air |  |
| 22 | infinity | 1.229 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0.6816 | 4.0205E-01 | -2.7346E-01 | 5.6557E-02 | 1.5457E-02 | -2.7008E-03 |
| 2 | 3.9992 | 3.5659E-01 | -2.7158E-01 | 7.1059E-02 | 1.3387E-03 | 1.5767E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 13 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 13 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
