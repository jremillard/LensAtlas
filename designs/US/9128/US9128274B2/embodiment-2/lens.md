# Zoom lens, 13 elements, 4.59 to 130.1 mm

- lens: US9128274B2/embodiment-2
- source: US9128274B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 130.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system". It has 13 elements and 5
aspheric surfaces. The focal length is 4.59 to 130.1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | not given | not given | 0.5 | 27.54 | 8.71 | 10.17 |
| 2 | 85.32 | not given | not given | 25.48 | 2.55 | 9.64 | 9.19 |
| 3 | 130.1 | not given | not given | 26.23 | 1.8 | 15.67 | 3.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.709 | 1 | 1.903658 / 31.315 | element 1 |
| 2 | 38.958 | 7.765 | 1.496997 / 81.6084 | element 2 |
| 3 | -308.65 | 0.15 | air |  |
| 4 | 36.183 | 5.116 | 1.496997 / 81.6084 | element 3 |
| 5 | 200.72 | 0.15 | air |  |
| 6 | 26.056 | 4.089 | 1.496997 / 81.6084 | element 4 |
| 7 | 64.577 | d7 | air |  |
| 8 | 70.377 | 0.5 | 1.882023 / 37.2213 | element 5 |
| 9 | 6.028 | 4.025 | air |  |
| 10 | -14.102 | 0.5 | 1.7725 | element 6 |
| 11 | 24.431 | 0.15 | air |  |
| 12 | 15.633 | 2.048 | 2.0017 / 19.317 | element 7, asphere |
| 13 | -417.451 | d13 | air | asphere |
| 14 | infinity | 0.4 | air | stop |
| 15 | 11.599 | 2.84 | 1.8061 / 40.7306 | element 8, asphere |
| 16 | -122.663 | 0.1 | air | asphere |
| 17 | 10.129 | 2.685 | 1.496997 / 81.6084 | element 9 |
| 18 | -171.11 | 0.45 | 1.903658 / 31.315 | element 10 |
| 19 | 7.523 | d19 | air |  |
| 20 | 14.606 | 2.737 | 1.58913 / 61.2509 | element 11 |
| 21 | -7.622 | 0.5 | 1.850249 / 32.1701 | element 12 |
| 22 | -93.531 | 0.15 | air |  |
| 23 | -129.147 | 2 | 1.834805 / 42.7218 | element 13 |
| 24 | -13.489 | d24 | air | asphere |
| 25 | infinity | 1.3 | 1.516798 / 64.1983 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 3.8E-04 | -1.19E-05 | 1.44E-07 | -6.86E-10 |
| 13 | 0 | 3.63E-04 | -9.94E-07 | 5.08E-08 | -1.25E-08 |
| 15 | 0 | -2.23E-05 | 2.08E-07 | -1.67E-08 | 3.38E-10 |
| 16 | 0 | 5.21E-05 | -3.89E-07 | 4.26E-09 | 1.27E-10 |
| 24 | 0 | -7.79E-05 | 6.96E-07 | 2.99E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 85.32 | mm | 0.341 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 130.1 | mm | 0.52 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
