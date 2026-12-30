# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.71 to 2.1

- lens: US8270092B2/example-2
- source: US8270092B2
- example: Example 2, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.71 to 2.1
- half_field_deg: 30.9 to 20.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.71 to 2.1, with a half field of 30.9 to 20.2 degrees. The table gives 3 positions.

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
  F/1.71 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.71 | 30.9 | 1.377 | 1.48 | 0.124 | 0.026 | -0.001874918 | 93.212 |
| 2 | 1.42 | not given | not given | 0.747 | 0.97 | 0.75 | 0.535 | -0.003044793 | 132.34 |
| 3 | 1.6 | 2.1 | 20.2 | 0.597 | 0.684 | 0.974 | 0.744 | -0.001383198 | 149.104 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.667 | 0.229 | 1.491 / 57.6 | asphere |
| 2 | 12.152 | 0.513 | air | asphere |
| 3 | -3.399 | 0.082 | 1.713 / 53.9 |  |
| 4 | 1.644 | d4 | air |  |
| 5 | -29.727 | 0.169 | 1.834 / 37.2 |  |
| 6 | -3.959 | 0.005 | air |  |
| 7 | 2.063 | 0.226 | 1.7995 / 42.2 |  |
| 8 | 9.097 | d8 | air |  |
| 9 | 2.114 | 0.179 | 1.5163 / 64.1 |  |
| 10 | -16.961 | d10 | air |  |
| 11 | -2.687 | 0.055 | 1.8052 / 25.4 |  |
| 12 | 1.843 | 0.06 | air |  |
| 13 | -18.427 | 0.146 | 1.6385 / 55.4 |  |
| 14 | -1.517 | 0.071 | air |  |
| 15 | -0.853 | 0.082 | 1.8052 / 25.4 |  |
| 16 | 2.726 | 0.376 | 1.6516 / 58.5 |  |
| 17 | -1.31 | 0.034 | air |  |
| 18 | 10.292 | 0.296 | 1.8052 / 25.4 |  |
| 19 | -2.08 | d19 | air |  |
| 20 | 3.624 | 0.262 | 1.6031 / 60.6 |  |
| 21 | -5.013 | 0.666 | air |  |
| 22 | infinity | 1.436 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -81.0018 | 1.0354E-01 | -4.1499E-02 | 1.6873E-02 | -2.2482E-03 |
| 2 | -72.981 | 8.2281E-02 | -5.4829E-02 | 2.0869E-02 | -4.9802E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
