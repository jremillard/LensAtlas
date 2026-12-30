# Camera lens, 8 elements, 3.851 mm

- lens: US12693499B2/example-3
- source: US12693499B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.851
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by MAXELL, LTD. from the patent "Imaging lens system, camera module, in-vehicle
system, vehicle". It has 8 elements and 4 aspheric surfaces. The focal length is 3.851 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.244 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.219 | 1.474 | 1.806 / 40.7 | element 1, asphere |
| 2 | 4.083 | 5.115 | air | asphere |
| 3 | -7.974 | 3.347 | 1.569 / 56 | element 2 |
| 4 | -13.952 | 0.12 | air |  |
| 5 | 14.682 | 1.519 | 1.871 / 40.7 | element 3 |
| 6 | -52.714 | 0.488 | air |  |
| 7 | infinity | 2.791 | air |  |
| 8 | 14.904 | 1.728 | 1.773 / 49.6 | element 4 |
| 9 | -84.411 | 0.12 | air |  |
| 10 | 9.021 | 3.601 | 1.593 / 68.6 | element 5 |
| 11 | -9.172 | 0.005 | 1.517 / 43 | element 6 |
| 12 | -9.172 | 0.55 | 1.87 / 20 | element 7 |
| 13 | 13.245 | 0.873 | air | asphere |
| 14 | 8.421 | 1.901 | 1.619 / 63.9 | element 8, asphere |
| 15 | -49.122 | 0.3 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 3.778 | air |  |
| 18 | infinity | -0.007069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.238 | 2.46494E-04 | 1.15045E-05 | 8.6943E-07 | 4.8159E-10 |
| 2 | -1.706 | -8.92675E-04 | 7.3067E-06 | -1.24302E-06 | 5.5988E-09 |
| 13 | 0 | 2.31995E-04 | -2.39824E-05 | 9.65739E-07 | 0 |
| 14 | 0 | 0 | 0 | 0 | -1.85082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.851 | mm | 0.0154 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
