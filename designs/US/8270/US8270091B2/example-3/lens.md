# Projection lens with variable focal length, 7 elements, 1 mm, f/2.05

- lens: US8270091B2/example-3
- source: US8270091B2
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.05
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.05, with a half field of 27 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.05 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d17 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 27 | 1.089 | 0.107 | 0.000827373 | 125.5 |
| 2 | not given | not given | not given | 0.612 | 0.395 | 0.001405263 | 125.5 |
| 3 | 1 | not given | not given | 1.07 | 0.107 | 0.0007969303 | 543.28 |
| 4 | not given | not given | not given | 0.593 | 0.395 | 0.001361505 | 543.28 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.981 | 0.087 | 1.497 / 81.5 | asphere |
| 2 | 1.018 | d2 | air | asphere |
| 3 | 2.452 | 0.294 | 1.804 / 46.6 |  |
| 4 | -7.695 | 1.168 | air |  |
| 5 | infinity | 0.693 | air | mask, stop |
| 6 | 4.591 | 0.126 | 1.7292 / 54.7 |  |
| 7 | -2.206 | d7 | air |  |
| 8 | -1.011 | 0.054 | 1.8467 / 23.8 |  |
| 9 | 3.836 | 0.107 | air |  |
| 10 | -1.445 | 0.307 | 1.7292 / 54.7 |  |
| 11 | -1.226 | 0.197 | air |  |
| 12 | 28.093 | 0.31 | 1.755 / 52.3 |  |
| 13 | -1.575 | 0.011 | air |  |
| 14 | 2.076 | 0.247 | 1.603 / 65.4 |  |
| 15 | 94.059 | 0.68 | air |  |
| 16 | infinity | 1.206 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.8006E-01 | -5.0833E-01 | 6.2232E-01 | -5.4927E-01 | -1.9961E-01 | 1.191E+00 | -1.1188E+00 | 3.4251E-01 |
| 2 | 0 | 3.0086E-01 | -5.6231E-01 | 4.1603E-01 | -2.2972E-01 | -3.3204E-01 | 2.8901E-01 | 4.8068E-01 | -5.5007E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
