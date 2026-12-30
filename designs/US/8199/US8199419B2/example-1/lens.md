# Projection lens with variable focal length, 8 elements, 1 mm, f/2.04

- lens: US8199419B2/example-1
- source: US8199419B2
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.04
- half_field_deg: 26.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 8 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.04, with a half field of 26.9 degrees. The table gives 4 positions.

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
  F/2.04 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d19 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.04 | 26.9 | 1.316 | 0.154 | 0.108 | 0.0005572647 | 125.5 |
| 2 | not given | not given | not given | 0.906 | 0.338 | 0.333 | -0.0003985991 | 125.5 |
| 3 | 1 | not given | not given | 1.316 | 0.146 | 0.116 | -0.0007864821 | 543.27 |
| 4 | not given | not given | not given | 0.906 | 0.326 | 0.345 | -0.001796819 | 543.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.433 | 0.201 | 1.5101 / 56.2 | asphere |
| 2 | 8.778 | 0.305 | air | asphere |
| 3 | infinity | 0.071 | 1.4875 / 70.2 |  |
| 4 | 1.111 | d4 | air |  |
| 5 | 2.526 | 0.188 | 1.7995 / 42.2 |  |
| 6 | -7.472 | 0.38 | air |  |
| 7 | infinity | 1.216 | air | mask, stop |
| 8 | 6.831 | 0.144 | 1.6968 / 55.5 |  |
| 9 | -1.996 | d9 | air |  |
| 10 | -1.239 | 0.054 | 1.8467 / 23.8 |  |
| 11 | 3.651 | 0.095 | air |  |
| 12 | -1.537 | 0.283 | 1.623 / 58.2 |  |
| 13 | -1.321 | 0.172 | air |  |
| 14 | 10.008 | 0.241 | 1.6031 / 60.6 |  |
| 15 | -1.754 | d15 | air |  |
| 16 | 1.593 | 0.228 | 1.623 / 58.2 |  |
| 17 | 8.939 | 0.73 | air |  |
| 18 | infinity | 1.206 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4851E-02 | 6.4538E-01 | 7.6153E-01 | -4.0697E+00 | 6.6351E+00 | -6.0944E+00 | 3.2512E+00 | -7.7827E-01 |
| 2 | 0 | -3.2949E-02 | 9.0247E-01 | -9.3936E-01 | 1.9961E+00 | -3.8931E+00 | 2.7806E+00 | 5.9059E-01 | -1.0156E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
