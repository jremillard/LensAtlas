# Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9

- lens: US4906077A/example-1
- source: US4906077A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.9
- half_field_deg: 30.6 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in a
compact camera". It has 7 elements and one aspheric surface. The focal length is 36 to 68 mm at
f/3.6 to 6.9, with a half field of 30.6 to 17.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.6 | 11.55 | 9.707983 |
| 2 | 50 | 5.1 | 23.4 | 6.741 | 23.4574 |
| 3 | 68 | 6.9 | 17.7 | 3.467 | 41.139492 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.482 | 1.879 | 1.49186 / 57.4 | element 1 |
| 2 | 28.35 | 2.1 | air | asphere |
| 3 | -22.302 | 6.552 | 1.74 / 28.3 | element 2 |
| 4 | -32.334 | 3.695 | air |  |
| 5 | 37.359 | 4.178 | 1.589 / 48.6 | element 3 |
| 6 | -10.353 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -17.94 | d7 | air |  |
| 8 | -45.199 | 3.01 | 1.80518 / 25.4 | element 5 |
| 9 | -17.234 | 2.203 | air |  |
| 10 | -14.78 | 1.35 | 1.834 / 37.2 | element 6 |
| 11 | -49.158 | 2.289 | air |  |
| 12 | -16.91 | 1.4 | 1.834 / 37.2 | element 7 |
| 13 | -54.155 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.9440396E-05 | -1.0963057E-07 | 8.794083E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.71 | mm | 0.0388 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.45 | mm | 0.0938 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.13 | mm | 0.165 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the distance d7 at position 2 is 6.741, not 6.471; two digits are swapped
  in the patent. With 6.741 the focal length at position 2 is 50.00 mm and the back focus 23.46 mm
  (printed 50.0 and 23.45). As printed they are 51.12 and 24.55.
