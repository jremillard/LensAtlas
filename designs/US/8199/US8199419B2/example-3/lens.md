# Projection lens with variable focal length, 8 elements, 1 mm, f/2.05

- lens: US8199419B2/example-3
- source: US8199419B2
- example: Example 3, in text.md
- type: projection lens
- elements: 8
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
focusing lens and projection display device". It has 8 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.05, with a half field of 27 degrees. The table gives 4 positions.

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
| 1 | 1 | 2.05 | 27 | 1.476 | 0.117 | 0.068 | 0.0009479767 | 125.77 |
| 2 | not given | not given | not given | 1.049 | 0.283 | 0.329 | 0.001059939 | 125.77 |
| 3 | 1 | not given | not given | 1.476 | 0.109 | 0.077 | 0.0001186315 | 544.48 |
| 4 | not given | not given | not given | 1.049 | 0.271 | 0.341 | 0.0008432151 | 544.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.274 | 0.076 | 1.4875 / 70.2 |  |
| 2 | 1.182 | 0.106 | air |  |
| 3 | -9.516 | 0.174 | 1.5101 / 56.2 | asphere |
| 4 | 4.285 | d4 | air | asphere |
| 5 | 2.449 | 0.186 | 1.7859 / 44.2 |  |
| 6 | -7.705 | 0.191 | air |  |
| 7 | infinity | 1.404 | air | mask, stop |
| 8 | 8.81 | 0.146 | 1.6968 / 55.5 |  |
| 9 | -1.952 | d9 | air |  |
| 10 | -1.259 | 0.054 | 1.8052 / 25.4 |  |
| 11 | 3.569 | 0.069 | air |  |
| 12 | -2.749 | 0.278 | 1.6968 / 55.5 |  |
| 13 | -1.728 | 0.337 | air |  |
| 14 | 10.852 | 0.297 | 1.497 / 81.5 |  |
| 15 | -1.776 | d15 | air |  |
| 16 | 1.869 | 0.238 | 1.6516 / 58.5 |  |
| 17 | 18.494 | 0.742 | air |  |
| 18 | infinity | 1.209 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.3801E-02 | 1.3771E+00 | -5.0361E-01 | -1.206E+00 | 5.4892E-01 | 1.6267E+00 | -1.2006E+00 | 2.037E-01 |
| 4 | 0 | -1.1271E-02 | 1.1502E+00 | -5.8527E-02 | -8.2654E-01 | -7.9813E-01 | 9.2505E-01 | 2.8808E+00 | -2.2908E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Misprint corrected: A6 of surface 4 is printed as -8.2654E+00, -8.2654E-01 is meant. Only then is
  the image sharp away from the axis at all four positions.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
