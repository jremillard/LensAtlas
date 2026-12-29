# Zoom lens, 3 elements, 39.3 to 68.2 mm, f/4.1 to 7

- lens: US5327290A/example-10
- source: US5327290A
- example: Example 10, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 68.2
- f_number: 4.1 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 3 elements and 5 aspheric surfaces. The focal length is 39.3 to 68.2 mm at f/4.1 to 7. The table
gives 3 positions.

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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.1 | not given | 22.876 | 10.839829 |
| 2 | 51.8 | 5.3 | not given | 18.367 | 22.888425 |
| 3 | 68.2 | 7 | not given | 14.943 | 38.747003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.463 | 1 | 1.8335 / 21 | element 1, asphere |
| 2 | -209.509 | 5.349 | air | asphere |
| 3 | -334.805 | 4.989 | 1.5168 / 64.2 | element 2 |
| 4 | -11.561 | d4 | air | asphere |
| 5 | -24.139 | 1.044 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 144.891 | d6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.7563 | -5.7377E-05 | -2.8791E-07 | -2.5981E-08 | 7.1952E-10 | -1.791E-11 |
| 2 | -1.95676 | 3.2319E-05 | 3.1975E-07 | -2.9096E-09 | -8.6424E-11 | -1.6278E-12 |
| 4 | 0.1348 | 3.4973E-05 | 1.3838E-07 | 6.5555E-10 | -9.2932E-12 | 4.8225E-13 |
| 5 | 1.5432 | 5.5479E-05 | -1.6122E-07 | 2.2221E-09 | -5.3141E-11 | 2.6081E-13 |
| 6 | -3.2241 | 2.6936E-05 | 2.7385E-09 | -2.5504E-09 | 1.184E-11 | 1.107E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 51.8 | mm | 0.207 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
