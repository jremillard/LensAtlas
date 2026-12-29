# Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6

- lens: US5327290A/example-32
- source: US5327290A
- example: Example 32, in text.md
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
has 4 elements and 4 aspheric surfaces. The focal length is 29 to 53.3 mm at f/4.1 to 7.6. The table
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
| 1 | 29 | 4.1 | not given | 13.305 | 6.186235 |
| 2 | 39.3 | 5.8 | not given | 8.179 | 17.506245 |
| 3 | 53.3 | 7.6 | not given | 4.399 | 32.862393 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.75 | 3.2 | 1.5834 / 30.23 | element 1, asphere |
| 2 | -46.965 | 1.5 | air | asphere |
| 3 | 42.359 | 8.609 | 1.51728 / 69.68 | element 2 |
| 4 | -11.648 | d4 | air |  |
| 5 | -24.045 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -17.77 | 5.5 | air | asphere |
| 7 | -10.781 | 1.044 | 1.8075 / 35.43 | element 4 |
| 8 | -34.64 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.168 | 1.5318E-04 | 1.2171E-06 | -1.3072E-08 |
| 2 | 0.1369 | 2.6026E-04 | 2.6458E-06 | 7.343E-09 |
| 5 | -0.3769 | 4.5079E-05 | 1.7834E-07 | 2.6092E-09 |
| 6 | 0 | 4.1364E-06 | 1.4385E-08 | 2.356E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 32 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | lens table of Example 32 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 32 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
