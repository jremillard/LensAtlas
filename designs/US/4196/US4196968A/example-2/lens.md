# Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5

- lens: US4196968A/example-2
- source: US4196968A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.46
- f_number: 3.5
- half_field_deg: 42 to 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 1 to 1.46 mm at f/3.5, with a half
field of 42 to 31.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | s8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 42 | 0.6412 | 0.5924 | 1.496737 |
| 2 | 1.2 | 3.5 | not given | 0.3652 | 0.3164 | 1.671892 |
| 3 | 1.46 | 3.5 | 31.3 | 0.1209 | 0.0721 | 1.898007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9614 | 0.1422 | 1.58913 / 61.1 | element 1 |
| 2 | 9.1414 | 0.0041 | air |  |
| 3 | 1.8778 | 0.0488 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6423 | 0.3088 | air |  |
| 5 | 7.179 | 0.0528 | 1.6779 / 50.7 | element 3 |
| 6 | 1.2023 | 0.1881 | air |  |
| 7 | 1.1365 | 0.1219 | 1.80518 / 25.4 | element 4, asphere |
| 8 | 2.2346 | d8 | air |  |
| 9 | 1.7117 | 0.2832 | 1.8061 / 40.9 | element 5 |
| 10 | -5.6534 | 0.0926 | air |  |
| 11 | 0.8377 | 0.1016 | 1.8061 / 40.9 | element 6 |
| 12 | 2.6212 | 0.0913 | air |  |
| 13 | -2.1878 | 0.1593 | 1.84666 / 23.9 | element 7 |
| 14 | 0.8525 | 0.0731 | air |  |
| 15 | -8.3985 | 0.0914 | 1.51633 / 64.1 | element 8 |
| 16 | -0.9428 | 0.0041 | air |  |
| 17 | -34.2275 | 0.0943 | 1.51633 / 64.1 | element 9 |
| 18 | -1.1567 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.52119E-02 | 1.04986E-01 | 2.0058E-01 | -3.38823E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 1.46 | mm | 0.00584 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aspheres: the formula is only a picture in the text. A1 is the coefficient of r^4, because the
  patent calls phi = 8 (N'-N) A1 the third-order coefficient.
