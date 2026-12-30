# Projection lens with variable focal length, 8 elements, 1 mm, f/2.04

- lens: US8270091B2/example-2
- source: US8270091B2
- example: Example 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.04
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 8 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.04, with a half field of 27 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d19 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.04 | 27 | 1.096 | 0.109 | 0.0006426566 | 125.4 |
| 2 | not given | not given | not given | 0.574 | 0.386 | 0.001391338 | 125.4 |
| 3 | 1 | not given | not given | 1.078 | 0.109 | 0.0004528665 | 542.84 |
| 4 | not given | not given | not given | 0.555 | 0.386 | 0.001587517 | 542.84 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.438 | 0.071 | 1.497 / 81.5 |  |
| 2 | 1.471 | 0.415 | air |  |
| 3 | -7.008 | 0.174 | 1.5101 / 56.2 | asphere |
| 4 | 3.727 | d4 | air | asphere |
| 5 | 2.332 | 0.247 | 1.804 / 46.6 |  |
| 6 | -11.187 | 0.923 | air |  |
| 7 | infinity | 0.989 | air | mask, stop |
| 8 | 7.12 | 0.132 | 1.755 / 52.3 |  |
| 9 | -2.049 | d9 | air |  |
| 10 | -1.089 | 0.054 | 1.8467 / 23.8 |  |
| 11 | 3.708 | 0.195 | air |  |
| 12 | -1.616 | 0.283 | 1.7292 / 54.7 |  |
| 13 | -1.425 | 0.037 | air |  |
| 14 | 11.526 | 0.317 | 1.6968 / 55.5 |  |
| 15 | -1.569 | 0.011 | air |  |
| 16 | 1.787 | 0.242 | 1.6204 / 60.3 |  |
| 17 | 8.229 | 0.701 | air |  |
| 18 | infinity | 1.205 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.7887E-02 | 9.6035E-01 | -3.4034E-01 | -8.5506E-01 | 4.0211E-01 | 7.9494E-01 | -6.1422E-01 | 6.562E-02 |
| 4 | 0 | -7.1676E-03 | 8.1755E-01 | -1.1347E-01 | -4.3721E-01 | -5.7201E-01 | 5.1001E-01 | 1.2359E+00 | -1.0301E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Misprint corrected: A6 of surface 3 is printed as -8.5506E+00, -8.5506E-01 is meant. Only then is
  the image sharp away from the axis at all four positions.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
