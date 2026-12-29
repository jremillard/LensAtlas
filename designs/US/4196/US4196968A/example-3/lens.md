# Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5

- lens: US4196968A/example-3
- source: US4196968A
- example: Example 3, in text.md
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
| 1 | 1 | 3.5 | 42 | 0.6516 | 0.5865 | 1.499371 |
| 2 | 1.2 | 3.5 | not given | 0.3739 | 0.3088 | 1.673304 |
| 3 | 1.46 | 3.5 | 31.3 | 0.128 | 0.0629 | 1.897908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9645 | 0.1546 | 1.58913 / 61.1 | element 1 |
| 2 | 12.7739 | 0.0041 | air |  |
| 3 | 2.0214 | 0.0488 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6757 | 0.3091 | air |  |
| 5 | 14.6011 | 0.0529 | 1.6779 / 50.7 | element 3 |
| 6 | 1.1185 | 0.1737 | air |  |
| 7 | 1.0523 | 0.1114 | 1.80518 / 25.4 | element 4 |
| 8 | 2.1592 | d8 | air |  |
| 9 | 1.735 | 0.3063 | 1.8061 / 40.9 | element 5 |
| 10 | -8.4074 | 0.0549 | air |  |
| 11 | 0.8439 | 0.1041 | 1.79952 / 42.2 | element 6 |
| 12 | 3.3875 | 0.0927 | air |  |
| 13 | -2.3504 | 0.1594 | 1.84666 / 23.9 | element 7 |
| 14 | 0.8386 | 0.0732 | air |  |
| 15 | -9.5985 | 0.0915 | 1.51633 / 64.1 | element 8 |
| 16 | -1.1917 | 0.0041 | air |  |
| 17 | 30.7196 | 0.1301 | 1.51633 / 64.1 | element 9 |
| 18 | -0.9926 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 6.34163E-02 | 1.0939E-01 | 4.70527E-01 | -5.122549E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 1.46 | mm | 0.00584 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aspheres: the formula is only a picture in the text. A1 is the coefficient of r^4, because the
  patent calls phi = 8 (N'-N) A1 the third-order coefficient.
