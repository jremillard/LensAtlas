# Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8

- lens: US4844599A/example-7
- source: US4844599A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 68
- f_number: 2.8
- half_field_deg: 32.1 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 10 elements and one aspheric surface. The focal length is 36.2
to 68 mm at f/2.8, with a half field of 32.1 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 32.1 | 39.69 | 1.1 | 37.796079 |
| 2 | 50 | 2.8 | 23.4 | 17.45 | 8.73 | 37.792185 |
| 3 | 68 | 2.8 | 17.5 | 2 | 18.67 | 37.807349 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.146 | 2 | 1.79952 / 42.2 | element 1 |
| 2 | 25.46 | 8.87 | air |  |
| 3 | 7165.208 | 1.9 | 1.7725 / 49.6 | element 2 |
| 4 | 129.006 | 0.35 | air |  |
| 5 | 36.743 | 4.33 | 1.80518 / 25.4 | element 3 |
| 6 | 66.512 | 0.2 | 1.58921 / 41.1 | element 4 |
| 7 | 66.512 | d7 | air | asphere |
| 8 | 38.773 | 4.92 | 1.7725 / 49.6 | element 5 |
| 9 | -364.554 | 2.7 | air |  |
| 10 | 25.742 | 4.91 | 1.7725 / 49.6 | element 6 |
| 11 | 178.517 | 1.19 | air |  |
| 12 | -154.655 | 5.3 | 1.80518 / 25.4 | element 7 |
| 13 | 18.497 | 5.83 | air |  |
| 14 | 215.167 | 3.37 | 1.58144 / 40.7 | element 8 |
| 15 | -36.431 | d15 | air |  |
| 16 | -71.605 | 1.66 | 1.60342 / 38 | element 9 |
| 17 | -49.094 | 0 | air |  |
| 18 | -49.094 | 1.5 | 1.6968 / 55.5 | element 10 |
| 19 | -79.102 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 5.117E-07 | -2.6068E-09 | 5.6946E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8 | mm | 0.151 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.8 | mm | 0.151 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.8 | mm | 0.151 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens unit, which is a variable
  space.
