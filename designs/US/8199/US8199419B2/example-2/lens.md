# Projection lens with variable focal length, 8 elements, 1 mm, f/2.05

- lens: US8199419B2/example-2
- source: US8199419B2
- example: Example 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.05
- half_field_deg: 26.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 8 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.05, with a half field of 26.8 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.05 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d19 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 26.8 | 1.189 | 0.143 | 0.317 | 0.0009200864 | 125.5 |
| 2 | not given | not given | not given | 0.789 | 0.318 | 0.541 | -7.59476e-05 | 125.5 |
| 3 | 1 | not given | not given | 1.189 | 0.136 | 0.324 | -0.0006366349 | 543.31 |
| 4 | not given | not given | not given | 0.789 | 0.307 | 0.552 | -0.00151826 | 543.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.433 | 0.201 | 1.5101 / 56.2 | asphere |
| 2 | 8.674 | 0.309 | air | asphere |
| 3 | -46.857 | 0.071 | 1.5163 / 64.1 |  |
| 4 | 1.132 | d4 | air |  |
| 5 | 2.771 | 0.192 | 1.834 / 37.2 |  |
| 6 | -6.716 | 0.489 | air |  |
| 7 | infinity | 1.052 | air | mask, stop |
| 8 | 5.107 | 0.174 | 1.713 / 53.9 |  |
| 9 | -2.001 | d9 | air |  |
| 10 | -1.299 | 0.054 | 1.8467 / 23.8 |  |
| 11 | 3.009 | 0.087 | air |  |
| 12 | -1.526 | 0.278 | 1.623 / 58.2 |  |
| 13 | -1.307 | 0.249 | air |  |
| 14 | 8.535 | 0.235 | 1.6031 / 60.6 |  |
| 15 | -1.752 | d15 | air |  |
| 16 | 1.607 | 0.223 | 1.6031 / 60.6 |  |
| 17 | 9.285 | 0.685 | air |  |
| 18 | infinity | 1.206 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.8239E-02 | 5.9695E-01 | 7.8747E-01 | -4.0391E+00 | 6.6193E+00 | -6.1302E+00 | 3.3004E+00 | -7.9733E-01 |
| 2 | 0 | -1.2482E-02 | 8.3537E-01 | -8.8164E-01 | 2.0056E+00 | -3.9483E+00 | 2.8044E+00 | 6.8738E-01 | -1.0992E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
