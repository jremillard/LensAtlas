# Zoom lens, 6 elements, 68.2 to 36 mm, f/4.1

- lens: US4560253A/embodiment-1
- source: US4560253A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68.2 to 36
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 1 aspheric surface. The focal length is 68.2 to 36 mm at f/4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 68.2 | 4.1 | not given | 0.8 | 59.261113 |
| 2 | 50 | 4.1 | not given | 16.86 | 49.425565 |
| 3 | 36 | 4.1 | not given | 40.27 | 41.858095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.647 | 2 | 1.744 / 44.93 | element 1, asphere |
| 2 | 24.152 | 7 | air |  |
| 3 | 28.562 | 4.3 | 1.7552 / 27.51 | element 2 |
| 4 | 44.012 | d4 | air |  |
| 5 | 34.035 | 3 | 1.67 / 57.07 | element 3 |
| 6 | -291.28 | 0.15 | air |  |
| 7 | 22.42 | 2.8 | 1.67 / 57.07 | element 4 |
| 8 | 82.592 | 3.899 | air |  |
| 9 | -118.156 | 3.68 | 1.75 / 25.14 | element 5 |
| 10 | 18.081 | 3.6 | air |  |
| 11 | 2547.965 | 2.8 | 1.70055 / 30.11 | element 6 |
| 12 | -33.806 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.5960602E-07 | 4.1911782E-10 | 8.261163E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 1 is an asphere (marked * in the table). Its coefficients B, C and D are those of y^4, y^6
  and y^8 (text (15) to (19)).
- The printed total length l = 93.28 at the first position is the length of the lens and the image
  distance: 34.03 + 59.26 = 93.29.
