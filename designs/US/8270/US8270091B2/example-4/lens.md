# Projection lens with variable focal length, 8 elements, 1 mm, f/2.06

- lens: US8270091B2/example-4
- source: US8270091B2
- example: Example 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.06
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 8 elements with 1 aspheric surface. The focal
length is 1 mm at f/2.06, with a half field of 27 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.06 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d18 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.06 | 27 | 1.558 | 0.162 | -0.0004165697 | 125.35 |
| 2 | not given | not given | not given | 0.987 | 0.424 | -0.0002186057 | 125.35 |
| 3 | 1 | not given | not given | 1.534 | 0.162 | -0.0004058381 | 542.66 |
| 4 | not given | not given | not given | 0.963 | 0.424 | -0.0002031765 | 542.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.945 | 0.087 | 1.6667 / 48.3 |  |
| 2 | 1.205 | 0.008 | 1.5277 / 41.8 |  |
| 3 | 1.089 | d3 | air | asphere |
| 4 | 2.754 | 0.274 | 1.8348 / 42.7 |  |
| 5 | -8.88 | 1.112 | air |  |
| 6 | infinity | 0.837 | air | mask, stop |
| 7 | 4.477 | 0.122 | 1.755 / 52.3 |  |
| 8 | -2.657 | d8 | air |  |
| 9 | -0.895 | 0.054 | 1.8052 / 25.4 |  |
| 10 | 2.977 | 0.106 | air |  |
| 11 | -1.245 | 0.323 | 1.755 / 52.3 |  |
| 12 | -1.101 | 0.011 | air |  |
| 13 | 5.764 | 0.386 | 1.497 / 81.5 |  |
| 14 | -1.151 | 0.011 | air |  |
| 15 | 2.076 | 0.198 | 1.7292 / 54.7 |  |
| 16 | 21.412 | 0.678 | air |  |
| 17 | infinity | 1.205 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.9545E-03 | 5.9511E-02 | -7.2774E-01 | 1.5035E+00 | -1.0715E+00 | -9.8021E-01 | 1.9309E+00 | -8.8208E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
