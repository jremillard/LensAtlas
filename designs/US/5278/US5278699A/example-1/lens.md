# Zoom lens, 8 elements, 36.1 to 68 mm, f/4.6 to 8.5

- lens: US5278699A/example-1
- source: US5278699A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 4.6 to 8.5
- half_field_deg: 30.3 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 36.1 to 68 mm at f/4.6 to 8.5, with a half field of 30.3 to
17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.1 | 4.6 | 30.3 | 7.61 | 10.208288 |
| 2 | 50 | 6.3 | 23.1 | 4.91 | 21.557998 |
| 3 | 68 | 8.5 | 17.6 | 3.05 | 36.303395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.252 | 2.15 | 1.54072 / 47.2 | element 1 |
| 2 | 19.524 | 1.54 | air |  |
| 3 | -11.734 | 1.74 | 1.84666 / 23.8 | element 2 |
| 4 | -26.546 | 0.5 | air |  |
| 5 | -53.292 | 2.59 | 1.53172 / 48.9 | element 3 |
| 6 | -11.845 | 0.1 | air |  |
| 7 | 41.762 | 2.8 | 1.56732 / 42.8 | element 4 |
| 8 | -8.05 | 1.63 | 1.834 / 37.2 | element 5 |
| 9 | -16.685 | d9 | air |  |
| 10 | -23.722 | 2.29 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -13.547 | 2.64 | air |  |
| 12 | -9.495 | 1.33 | 1.7725 / 49.6 | element 7 |
| 13 | -19.558 | 1.66 | air |  |
| 14 | -10.925 | 1.44 | 1.83481 / 42.7 | element 8 |
| 15 | -23.115 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.6579924E-05 | 1.8523552E-06 | -1.0443598E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.19 | mm | 0.0408 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.54 | mm | 0.0862 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.22 | mm | 0.145 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
