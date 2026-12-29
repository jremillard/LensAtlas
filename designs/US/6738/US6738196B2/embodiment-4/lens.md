# Zoom projection lens, 13 elements, 1 mm

- lens: US6738196B2/embodiment-4
- source: US6738196B2
- example: Embodiment 4, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens with distortion
correction and projection optical apparatus using it". It has 13 elements and one aspheric surface.
The focal length is 1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.2538 | 0.3171 | 0.0286 | 0.2713 | 0.233041 |
| 2 | not given | not given | not given | 0.1852 | 0.2152 | 0.1582 | 0.3124 | 0.232912 |
| 3 | not given | not given | not given | 0.1342 | 0.1255 | 0.2738 | 0.3374 | 0.232936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2486 | 0.0563 | 1.80519 / 25.4 | element 1 |
| 2 | 0.7031 | 0.009 | 1.52771 / 41.8 | element 2 |
| 3 | 0.6627 | 0.3645 | air | asphere |
| 4 | -1.3791 | 0.0466 | 1.497 / 81.5 | element 3 |
| 5 | 4.2344 | d5 | air |  |
| 6 | -13.3753 | 0.147 | 1.816 / 46.6 | element 4 |
| 7 | -1.8031 | 0.0073 | air |  |
| 8 | 1.3149 | 0.2174 | 1.83481 / 42.7 | element 5 |
| 9 | -12.3879 | 0.4246 | air |  |
| 10 | -13.4357 | 0.0384 | 1.4875 / 70.2 | element 6 |
| 11 | 1.2583 | d11 | air |  |
| 12 | 1.6676 | 0.1852 | 1.51633 / 64.1 | element 7 |
| 13 | -0.8194 | 0.0348 | 1.834 / 37.2 | element 8 |
| 14 | -1.257 | d14 | air |  |
| 15 | 2.2313 | 0.0348 | 1.60342 / 38 | element 9 |
| 16 | 0.9515 | d16 | air |  |
| 17 | -0.5906 | 0.0419 | 1.84667 / 23.8 | element 10 |
| 18 | 2.763 | 0.2834 | 1.603 / 65.4 | element 11 |
| 19 | -0.8988 | 0.0072 | air |  |
| 20 | 24.9171 | 0.2414 | 1.83481 / 42.7 | element 12 |
| 21 | -1.4189 | 0.0073 | air |  |
| 22 | 2.5056 | 0.1848 | 1.834 / 37.2 | element 13 |
| 23 | -7.7238 | 0.0359 | air |  |
| 24 | infinity | 1.2906 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4166 | 3.633E-02 | -2.045E-02 | 7.839E-04 | 1.34E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- For an object at 105.2 in front of surface 1 the patent prints 0.2622, 0.1936 and 0.1426 for the
  space after surface 5.
