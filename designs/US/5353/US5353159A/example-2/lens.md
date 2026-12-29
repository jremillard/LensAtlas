# Zoom lens, 8 elements, 36.2 to 67.55 mm, f/4.52 to 7.66

- lens: US5353159A/example-2
- source: US5353159A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.52 to 7.66
- half_field_deg: 30.85 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 8 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.52 to 7.66,
with a half field of 30.85 to 23.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.52 | 30.85 | 3.5 | 10.159 | 6.999165 |
| 2 | 49.5 | 5.87 | 23.6 | 7.289 | 6.37 | 17.108392 |
| 3 | 67.55 | 7.66 | not given | 10.251 | 3.407 | 30.692986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.664 | 2.5185 | 1.80518 / 25.43 | element 1 |
| 2 | 10.1341 | 3.0742 | 1.48749 / 70.2 | element 2 |
| 3 | 21.3556 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -9.2733 | 1.0463 | 1.58904 / 53.2 | element 3 |
| 6 | -17.9885 | 1.785 | air |  |
| 7 | 351.4614 | 3.131 | 1.48749 / 70.2 | element 4 |
| 8 | -12.1155 | 0.2 | air |  |
| 9 | 42.799 | 2.0333 | 1.56384 / 60.69 | element 5 |
| 10 | -75.2257 | d10 | air | asphere |
| 11 | -17.8272 | 2.2 | 1.65016 / 39.39 | element 6 |
| 12 | -14.679 | 0.2 | air |  |
| 13 | -30.6024 | 1.4 | 1.757 / 47.87 | element 7 |
| 14 | -317.2613 | 3.5 | air |  |
| 15 | -18.7554 | 1.7 | 1.713 / 53.84 | element 8 |
| 16 | -83.4094 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.7746E-05 | 4.2452E-08 | 5.5561E-10 | -1.5989E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.109 | mm | 0.0684 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.691 | mm | 0.123 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
