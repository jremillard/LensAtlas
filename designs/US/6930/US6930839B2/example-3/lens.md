# Zoom lens, 5 elements, 6 to 17.3 mm, f/2.95 to 3.84

- lens: US6930839B2/example-3
- source: US6930839B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.3
- f_number: 2.95 to 3.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 5 elements and 6
aspheric surfaces. The focal length is 6 to 17.3 mm at f/2.95 to 3.84. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.95 | not given | 28.005 | 4.9 | 0.8 | 0.8 | 1.00301 |
| 2 | 12 | 3.6 | not given | 8.738 | 5.414 | 2.578 | 2.807 | 1.004557 |
| 3 | 17.3 | 3.84 | not given | 1.125 | 4.248 | 8.087 | 1.046 | 1.004778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.689 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 8.018 | d2 | air | asphere |
| 3 | 5.404 | 2.577 | 1.70206 / 53.53 | element 2 |
| 4 | -4231.909 | 0.9 | air |  |
| 5 | infinity | 1.271 | air | stop |
| 6 | -10.108 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 19.972 | d7 | air | asphere |
| 8 | 12.483 | 2.589 | 1.69005 / 54.04 | element 4 |
| 9 | -18.055 | d9 | air |  |
| 10 | 7.794 | 1.157 | 1.80518 / 25.43 | element 5, asphere |
| 11 | 5.486 | d11 | air | asphere |
| 12 | infinity | 2 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.5783E-04 | 2.9784E-06 | -8.3049E-08 | 6.9898E-10 |
| 2 | 0 | -3.7748E-04 | 4.6708E-06 | -3.3213E-07 | 3.0433E-09 |
| 6 | 0 | -3.6757E-03 | 3.6847E-04 | -1.0565E-05 | -2.0504E-06 |
| 7 | 0 | -2.1103E-03 | 4.6641E-04 | -2.624E-05 | 0 |
| 10 | 0 | -5.7224E-03 | -6.2282E-06 | 4.6111E-06 | -3.9249E-07 |
| 11 | 0 | -8.1522E-03 | 1.6684E-04 | -5.3316E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
