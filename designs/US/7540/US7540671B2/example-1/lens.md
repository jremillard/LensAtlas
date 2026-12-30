# Zoom lens, 5 elements, 4.4 to 6.23 mm, f/2.8 to 3.3

- lens: US7540671B2/example-1
- source: US7540671B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.4 to 6.23
- f_number: 2.8 to 3.3
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 5 elements and 4 aspheric surfaces. The focal length is 4.4 to 6.23 mm at
f/2.8 to 3.3, with a half field of 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 3 | 3.16 | 4.24 | 0.732247 |
| 2 | 6.23 | 3.3 | not given | 1.38 | 5.47 | 0.717364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.781 | 0.6 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 3.177 | 0.66 | air | asphere |
| 3 | 6.332 | 0.62 | 1.84666 / 23.78 | element 2 |
| 4 | 24.596 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 2.662 | 0.95 | 1.51633 / 64.14 | element 3, asphere |
| 7 | -6.827 | 0.1 | air |  |
| 8 | 9.099 | 0.86 | 1.8061 / 40.92 | element 4 |
| 9 | -2.887 | 0.61 | 1.68893 / 31.07 | element 5 |
| 10 | 3.039 | d10 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 298.089 | -1.32975E-02 | 2.40059E-03 | -1.12956E-04 | -1.24655E-04 |
| 2 | -6.673 | 7.26462E-03 | -2.6728E-03 | 1.15842E-03 | -1.24655E-04 |
| 6 | -1.68 | 3.59073E-03 | -9.37097E-04 | 1.54936E-04 | -3.54681E-05 |
| 10 | 1.84 | 6.69764E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.23 | mm | 0.0249 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
