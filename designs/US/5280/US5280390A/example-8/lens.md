# Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-8
- source: US5280390A
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.9 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 39.4 to 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 25.9 to 48.7 mm at f/3.9 to 7.3, with a half field of 39.4 to
24.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.0745 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.9 | 3.9 | 39.4 | 7.978 | 8.825063 |
| 2 | 48.7 | 7.3 | 24.2 | 1.972 | 35.867487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1443.794 | 1.4 | 1.834 / 37.2 | element 1 |
| 2 | 11.812 | 2.772 | air |  |
| 3 | 67.472 | 3.916 | 1.58144 / 40.8 | element 2 |
| 4 | -194.81 | 0.2 | air |  |
| 5 | 15.316 | 2.858 | 1.71736 / 29.5 | element 3 |
| 6 | 60.943 | 4.903 | air |  |
| 7 | 19.762 | 3.619 | 1.48749 / 70.2 | element 4 |
| 8 | -10.49 | 1.37 | 1.84666 / 23.8 | element 5 |
| 9 | -17.287 | 2.149 | air |  |
| 10 | -21.898 | 1.4 | 1.58913 / 61.2 | element 6 |
| 11 | -15.336 | d11 | air | asphere |
| 12 | -17.425 | 2.405 | 1.80518 / 25.4 | element 7 |
| 13 | -12.709 | 3.121 | air |  |
| 14 | -11.727 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -20.27 | 1.83 | air |  |
| 16 | -12.933 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -37.75 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 9.4263001E-05 | 5.4581618E-07 | -2.4459758E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.9 | mm | 0.104 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.83 | mm | 0.0353 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.88 | mm | 0.144 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is inside the first lens group, in front of its last lens, so between
  surfaces 9 and 10, without a distance. The middle of the space is taken.
