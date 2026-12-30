# Zoom lens, 5 elements, 3.6 to 10.8 mm, f/2.8 to 4.87

- lens: US7227697B2/example-7
- source: US7227697B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 10.8
- f_number: 2.8 to 4.87
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and electronics
incorporating the same". It has 5 elements and 6 aspheric surfaces. The focal length is 3.6 to 10.8
mm at f/2.8 to 4.87, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2.8 | 3 | 4.4 | 0.44 | 0.94 | 0.551637 |
| 2 | 6.236 | 3.77 | not given | 2.18 | 0.53 | 3.07 | 0.474853 |
| 3 | 10.8 | 4.87 | not given | 0.26 | 1.07 | 4.46 | 0.363152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.769 | 0.5 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 3.126 | 0.7 | 1.84666 / 23.78 | element 2 |
| 3 | 3.947 | d3 | air | asphere |
| 4 | infinity | -0.06 | air | stop |
| 5 | 1.992 | 1.21 | 1.497 / 81.54 | element 3, asphere |
| 6 | -2.932 | d6 | air | asphere |
| 7 | 15.805 | 0.5 | 1.60687 / 27.03 | element 4 |
| 8 | 1.891 | d8 | air | asphere |
| 9 | -4.095 | 0.73 | 1.84666 / 23.78 | element 5 |
| 10 | -3.011 | 2.47 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.72926E-03 | 1.15286E-03 | -5.2679E-05 |
| 3 | 0 | -8.8981E-03 | 1.48887E-03 | 5.88055E-05 |
| 5 | -1.007 | 1.59735E-03 | -2.61339E-03 | 0 |
| 6 | 0 | 3.08596E-02 | -1.0271E-02 | 1.6186E-03 |
| 8 | -0.405 | -6.12497E-03 | 2.4745E-02 | -4.85178E-03 |
| 10 | -1.024 | -1.06816E-03 | -6.43565E-04 | 5.39028E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 6.236 | mm | 0.0249 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 10.8 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
