# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-16
- source: US5327290A
- example: Example 16, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 7.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 2 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.06 | 8.825812 |
| 2 | 58.5 | 5.3 | not given | 5.249 | 24.817538 |
| 3 | 86.6 | 7.9 | not given | 2.04 | 48.303847 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.888 | 1.8 | 1.5168 / 64.2 | element 1 |
| 2 | 49.855 | 1.2 | air |  |
| 3 | -17.949 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -37.815 | 4.675 | air |  |
| 5 | 35.945 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -16.745 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -70.68 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -102.492 | 6 | air |  |
| 10 | -9.637 | 1.044 | 1.7495 / 50 | element 5 |
| 11 | -21.15 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1 | 2.9669E-05 | 1.1162E-07 | -1.6093E-09 | 1.5341E-11 | 7.173E-14 |
| 8 | 0 | 5.8053E-05 | 2.405E-08 | 1.0665E-08 | -1.2709E-10 | 8.7161E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
