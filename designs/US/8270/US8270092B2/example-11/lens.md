# Projection zoom lens, 11 elements, 1 to 1.66 mm, f/1.71 to 2.11

- lens: US8270092B2/example-11
- source: US8270092B2
- example: Example 11, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.66
- f_number: 1.71 to 2.11
- half_field_deg: 33.8 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.66 mm at
f/1.71 to 2.11, with a half field of 33.8 to 21.7 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.71 | 33.8 | 1.422 | 1.418 | 0.421 | 0.034 | 0.0013228 | 93.448 |
| 2 | 1.4 | not given | not given | 0.806 | 0.781 | 1.007 | 0.695 | 0.0009087704 | 130.817 |
| 3 | 1.66 | 2.11 | 21.7 | 0.613 | 0.283 | 1.307 | 1.084 | 0.001356653 | 155.189 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.094 | 0.218 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.646 | air | asphere |
| 3 | -3.853 | 0.087 | 1.6127 / 58.7 |  |
| 4 | 1.687 | d4 | air |  |
| 5 | -53.936 | 0.264 | 1.834 / 37.2 |  |
| 6 | -4.775 | 0.018 | air |  |
| 7 | 2.295 | 0.199 | 1.834 / 37.2 |  |
| 8 | 6.036 | d8 | air |  |
| 9 | 2.485 | 0.218 | 1.4875 / 70.2 |  |
| 10 | -8.499 | d10 | air |  |
| 11 | -4.32 | 0.057 | 1.8052 / 25.4 |  |
| 12 | 2.214 | 0.055 | air |  |
| 13 | 8.761 | 0.173 | 1.8 / 29.8 |  |
| 14 | -2.316 | 0.099 | air |  |
| 15 | -1.039 | 0.068 | 1.8467 / 23.8 |  |
| 16 | 3.425 | 0.384 | 1.497 / 81.5 |  |
| 17 | -1.424 | 0.121 | air |  |
| 18 | 27.768 | 0.35 | 1.8 / 29.8 |  |
| 19 | -1.917 | d19 | air |  |
| 20 | 3.092 | 0.289 | 1.603 / 65.4 |  |
| 21 | -10.948 | 0.738 | air |  |
| 22 | infinity | 1.508 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.9973 | 8.152E-02 | 6.4492E-01 | -1.2259E+00 | 7.8408E-01 | -1.0583E-01 | -5.552E-02 | 4.3623E-02 | -4.7745E-02 | -3.215E-03 | 2.622E-02 | -8.305E-03 |
| 2 | 0 | 2.6681E-01 | -5.5883E-01 | 2.1748E+00 | -3.7861E+00 | 2.1659E+00 | 6.2188E-01 | -4.9144E-01 | -5.7989E-01 | 1.035E-01 | 3.787E-01 | -1.541E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 21 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 21 |
| f_3 | focal length | position 3 | 1.66 | mm | 0.00664 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
