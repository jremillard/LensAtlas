# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8.1

- lens: US5327290A/example-24
- source: US5327290A
- example: Example 24 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 4.675 | 10.793 | 10.34773 |
| 2 | 58.5 | 5.4 | 5.375 | 5.366 | 28.15073 |
| 3 | 86.6 | 8.1 | 5.365 | 2.04 | 53.36985 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.116 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 372.674 | 0.92 | air |  |
| 3 | -17.427 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -88.486 | d4 | air |  |
| 5 | 24.246 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -16.165 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -39.855 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -32.3 | 6 | air |  |
| 10 | -10.773 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 11 | -36.126 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1 | 4.3908E-05 | 6.397E-08 | -8.3033E-10 | -1.2806E-11 | 2.2826E-13 |
| 8 | 0 | 4.2879E-05 | 1.1443E-07 | -2.6072E-10 | -4.0034E-11 | 0 |
| 10 | 0 | 5.2763E-06 | 9.7538E-08 | -4.6057E-09 | 7.8205E-11 | 1.3158E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 24 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 24 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
