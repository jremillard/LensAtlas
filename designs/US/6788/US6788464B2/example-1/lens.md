# Zoom lens, 16 elements, 29 to 101.44 mm, f/4.16 to 5.26

- lens: US6788464B2/example-1
- source: US6788464B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.44
- f_number: 4.16 to 5.26
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 16 elements and one aspheric surface. The focal length is 29 to 101.44 mm at f/4.16 to
5.26, with a half field of 36.75 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.16 | 36.75 | 2.28 | 13.91 | 0.8 | 9.13 | 38.124621 |
| 2 | 48.73 | not given | not given | 12.25 | 7.96 | 4.16 | 5.77 | 47.613595 |
| 3 | 101.44 | 5.26 | 12.05 | 28.44 | 1.34 | 6.49 | 3.43 | 51.546598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.591 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 54.43 | 7.79 | 1.622992 / 58.2 | element 2 |
| 3 | 1851.906 | 0.2 | air |  |
| 4 | 41.822 | 6.07 | 1.712995 / 53.9 | element 3 |
| 5 | 115.785 | d5 | air |  |
| 6 | 92.731 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 12.487 | 4.75 | air |  |
| 8 | -35.612 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 33.983 | 0.2 | air |  |
| 10 | 24.005 | 4.55 | 1.84666 / 23.8 | element 6 |
| 11 | -41.539 | 0.5 | air |  |
| 12 | -24.641 | 1 | 1.772499 / 49.6 | element 7 |
| 13 | -67.354 | d13 | air |  |
| 14 | infinity | 0.39 | air | stop |
| 15 | 27.872 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 14.768 | 5.3 | 1.603112 / 60.6 | element 9 |
| 17 | -35.206 | d17 | air |  |
| 18 | 22.069 | 3.27 | 1.517417 / 52.4 | element 10 |
| 19 | -24.545 | 1 | 1.834807 / 42.7 | element 11 |
| 20 | 4016.395 | 1.8 | air |  |
| 21 | -62.727 | 2.82 | 1.84666 / 23.8 | element 12 |
| 22 | -14.382 | 1 | 1.72342 / 38 | element 13 |
| 23 | 44.669 | d23 | air |  |
| 24 | -6743.672 | 3.83 | 1.583126 / 59.4 | element 14 |
| 25 | -26.332 | 0.15 | air | asphere |
| 26 | 60.361 | 5.25 | 1.517417 / 52.4 | element 15 |
| 27 | -25.811 | 1.72 | air |  |
| 28 | -19.913 | 1.4 | 1.805181 / 25.4 | element 16 |
| 29 | -134.908 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | 1.45326E-06 | -1.66852E-08 | 2.67704E-10 | -1.39088E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 48.73 | mm | 0.195 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.44 | mm | 0.406 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
