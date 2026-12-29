# Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6

- lens: US5327290A/example-34
- source: US5327290A
- example: Example 34, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 53.3
- f_number: 4.1 to 7.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 2 aspheric surfaces. The focal length is 29 to 53.3 mm at f/4.1 to 7.6. The table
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

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | not given | 11.848 | 5.500275 |
| 2 | 39.3 | 5.6 | not given | 7.676 | 15.508367 |
| 3 | 53.3 | 7.6 | not given | 4.6 | 29.083414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.066 | 2.75 | 1.84666 / 23.82 | element 1 |
| 2 | 25.096 | 2.906 | air | asphere |
| 3 | 112.796 | 6.401 | 1.5168 / 64.2 | element 2 |
| 4 | -9.551 | d4 | air |  |
| 5 | -31.468 | 2.7 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -27.442 | 5.6 | air |  |
| 7 | -9.324 | 1.3 | 1.717 / 47.86 | element 4 |
| 8 | -27.664 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.1705 | 2.1102E-04 | 5.6685E-07 | 1.3544E-07 |
| 5 | -0.906931 | 8.433E-05 | 6.5716E-07 | 4.7702E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 34 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | lens table of Example 34 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 34 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
