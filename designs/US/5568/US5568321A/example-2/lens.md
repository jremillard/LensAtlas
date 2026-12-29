# Zoom lens, 13 elements, 36.3 to 194 mm, f/5.7 to 7.16

- lens: US5568321A/example-2
- source: US5568321A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 194
- f_number: 5.7 to 7.16
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and one
aspheric surface. The focal length is 36.3 to 194 mm at f/5.7 to 7.16. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 36.3 | 5.7 | not given | 1.5 | 19.92 | 9.94 | 42.563059 |
| 2 | 194 | 7.16 | not given | 36.52 | 1.12 | 1.28 | 61.98926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.255 | 2.2 | 1.84666 / 23.9 | element 1 |
| 2 | 51.664 | 5.63 | 1.6516 / 58.5 | element 2 |
| 3 | -313.772 | 0.1 | air |  |
| 4 | 40.355 | 3.01 | 1.6968 / 55.5 | element 3 |
| 5 | 76.758 | d5 | air |  |
| 6 | 98.687 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 14.053 | 3.4 | air |  |
| 8 | -72.027 | 1.15 | 1.83481 / 42.7 | element 5 |
| 9 | 38.071 | 0.15 | air |  |
| 10 | 21.833 | 3.19 | 1.84666 / 23.9 | element 6 |
| 11 | -67.034 | 0.73 | air |  |
| 12 | -27.761 | 1.15 | 1.7725 / 49.6 | element 7 |
| 13 | 222.103 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 35.788 | 2.23 | 1.618 / 63.4 | element 8 |
| 16 | -68.632 | 0.15 | air |  |
| 17 | 24.908 | 6.1 | 1.48749 / 70.2 | element 9 |
| 18 | -23.291 | 2.02 | 1.85805 / 31.9 | element 10 |
| 19 | 425.365 | d19 | air |  |
| 20 | -262.155 | 2.63 | 1.6968 / 55.5 | element 11 |
| 21 | -29.007 | 6.58 | air |  |
| 22 | -54.9109 | 4.5 | 1.53256 / 45.9 | element 12, asphere |
| 23 | -11.79 | 1.8 | 1.7432 / 49.3 | element 13 |
| 24 | -80.96 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 22 | 0 | -1.72934E-05 | -7.18919E-08 | 1.5462E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
