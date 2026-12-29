# Zoom lens, 11 elements, 36 to 150 mm, f/4.6 to 11.5

- lens: US6661584B2/example-6
- source: US6661584B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 150
- f_number: 4.6 to 11.5
- half_field_deg: 31 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 36 to 150 mm at f/4.6 to 11.5, with
a half field of 31 to 8.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 0.54 | 13.27 | 7.35238 |
| 2 | 58.1 | not given | not given | 5.12 | 7.88 | 22.295925 |
| 3 | 150 | 11.5 | 8.2 | 13.39 | 0.91 | 77.434809 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.392 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -30.521 | 0.12 | air |  |
| 3 | 37.279 | 2.7 | 1.51633 / 64.1 | element 2 |
| 4 | -34.218 | d4 | air |  |
| 5 | -27.759 | 1 | 1.772499 / 49.6 | element 3 |
| 6 | 84.016 | 0.91 | air |  |
| 7 | 244.663 | 1.68 | 1.805181 / 25.4 | element 4 |
| 8 | -27.145 | 0.5 | air |  |
| 9 | infinity | 4.7 | air | stop |
| 10 | -12.534 | 0.8 | 1.834 / 37.2 | element 5 |
| 11 | -24.703 | 1.43 | air |  |
| 12 | -56.2 | 2.91 | 1.48749 / 70.2 | element 6 |
| 13 | -16.804 | 0.22 | air |  |
| 14 | 44.864 | 0.9 | 1.84666 / 23.9 | element 7 |
| 15 | 21.162 | 3.8 | 1.583126 / 59.4 | element 8 |
| 16 | -20.758 | d16 | air | asphere |
| 17 | -41.439 | 2.8 | 1.84666 / 23.9 | element 9 |
| 18 | -19.755 | 0.51 | air |  |
| 19 | -21.703 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 878.446 | 3.71 | air |  |
| 21 | -20.367 | 1.45 | 1.772499 / 49.6 | element 11 |
| 22 | -229.101 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 1.68502E-05 | 1.90134E-07 | -2.70365E-09 | 1.91024E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 58.1 | mm | 0.232 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
