# Projection lens with variable focal length, 8 elements, 1 mm, f/2.06

- lens: US8199419B2/example-5
- source: US8199419B2
- example: Example 5, in text.md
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d18 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.06 | 27 | 1.946 | 0.13 | 0.072 | 0.00143359 | 125.54 |
| 2 | not given | not given | not given | 1.484 | 0.273 | 0.392 | 0.0005701099 | 125.54 |
| 3 | 1 | not given | not given | 1.946 | 0.118 | 0.085 | 0.0007680383 | 543.45 |
| 4 | not given | not given | not given | 1.484 | 0.255 | 0.409 | 0.0006968694 | 543.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.89 | 0.087 | 1.6516 / 58.5 |  |
| 2 | 1.056 | 0.008 | 1.5277 / 41.8 |  |
| 3 | 0.949 | d3 | air | asphere |
| 4 | 2.222 | 0.202 | 1.804 / 46.6 |  |
| 5 | -11.045 | 0.353 | air |  |
| 6 | infinity | 1.166 | air | mask, stop |
| 7 | 30.918 | 0.115 | 1.7725 / 49.6 |  |
| 8 | -2.643 | d8 | air |  |
| 9 | -0.9 | 0.054 | 1.8467 / 23.8 |  |
| 10 | 6.279 | 0.08 | air |  |
| 11 | -1.347 | 0.314 | 1.713 / 53.9 |  |
| 12 | -1.169 | 0.011 | air |  |
| 13 | 14.03 | 0.323 | 1.497 / 81.5 |  |
| 14 | -1.198 | d14 | air |  |
| 15 | 2.075 | 0.249 | 1.7725 / 49.6 |  |
| 16 | 1417.836 | 0.679 | air |  |
| 17 | infinity | 1.206 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.6976E-02 | -1.6264E-01 | 9.0641E-02 | 2.7356E-01 | -9.5014E-01 | 3.5903E-02 | 1.6281E+00 | -1.3184E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
