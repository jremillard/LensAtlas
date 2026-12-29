# Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1

- lens: US5327290A/example-37
- source: US5327290A
- example: Example 37, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 77.6
- f_number: 3.6 to 7.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 77.6 mm at f/3.6 to 7.1. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.8 | 11.638352 |
| 2 | 59.3 | 5.4 | not given | 4.935 | 31.37967 |
| 3 | 77.6 | 7.1 | not given | 2.195 | 49.566079 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.501 | 4 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 13.309 | 4.331 | air |  |
| 3 | 49.305 | 4.523 | 1.5168 / 64.2 | element 2 |
| 4 | -11.675 | d4 | air | asphere |
| 5 | -28.492 | 3.134 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -23.938 | 5.963 | air | asphere |
| 7 | -11.057 | 1.044 | 1.7425 / 52.47 | element 4 |
| 8 | -31.509 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.08448 | -7.4248E-05 | -4.777E-07 | -1.1202E-08 | 2.0401E-10 | -3.8182E-12 |
| 4 | 0.6521 | 3.6959E-05 | 3.6908E-07 | 5.3794E-09 | 2.5381E-11 | -7.4858E-15 |
| 5 | -0.02221 | 7.1668E-05 | 2.8865E-08 | 6.0884E-09 | -6.4522E-11 | 6.0779E-14 |
| 6 | -0.00798 | 2.1076E-05 | 7.3683E-08 | 8.7149E-12 | -9.5783E-13 | -1.2345E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 37 in text.md |
| f_2 | focal length | position 2 | 59.3 | mm | 0.237 | printed | lens table of Example 37 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 37 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
