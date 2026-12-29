# Zoom lens, 6 elements, 29 to 67.3 mm, f/4.8 to 11.1

- lens: US5610767A/example-5
- source: US5610767A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.3
- f_number: 4.8 to 11.1
- half_field_deg: 35.9 to 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system with small
numbers of lenses and wide viewing angle". It has 6 elements and 2 aspheric surfaces. The focal
length is 29 to 67.3 mm at f/4.8 to 11.1, with a half field of 35.9 to 17.9 degrees. The table gives
3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29 | 4.8 | 35.9 | 7.54 | 10.571638 |
| 2 | 45 | 7.4 | 25.6 | 4.5 | 25.129915 |
| 3 | 67.3 | 11.1 | 17.9 | 2.65 | 45.618133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.8 | 2.09 | 1.834 / 37.2 | element 1 |
| 2 | -77.176 | 1.33 | air |  |
| 3 | 30.602 | 2.57 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 44.596 | 0.3 | air |  |
| 5 | 22.439 | 3.99 | 1.60311 / 60.7 | element 3 |
| 6 | -6.783 | 1.3 | 1.834 / 37.2 | element 4 |
| 7 | -10.118 | d7 | air |  |
| 8 | -23.229 | 2.58 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -14.406 | 3.13 | air |  |
| 10 | -6.736 | 1.4 | 1.7725 / 49.6 | element 6 |
| 11 | -27.192 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.0293624E-04 | -3.4728404E-06 | 0 |
| 8 | 0 | 1.8324926E-04 | 2.0839418E-06 | 6.3268298E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.56 | mm | 0.0422 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.15 | mm | 0.101 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 67.3 | mm | 0.269 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.6 | mm | 0.182 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
