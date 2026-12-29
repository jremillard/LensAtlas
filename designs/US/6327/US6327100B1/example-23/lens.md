# Zoom lens, 6 elements, 38.059 to 102.244 mm, f/4.6 to 11.37

- lens: US6327100B1/example-23
- source: US6327100B1
- example: Example 23, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.059 to 102.244
- f_number: 4.6 to 11.37
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 7
aspheric surfaces. The focal length is 38.059 to 102.244 mm at f/4.6 to 11.37. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.059 | 4.598 | not given | 0.25 | 2 | 1.31193 | 11.69348 | 9.198789 |
| 2 | 63.05 | 7.594 | not given | 2.29964 | 2.80499 | 1.35937 | 4.49808 | 33.175644 |
| 3 | 102.244 | 11.365 | not given | 0.25 | 3.74053 | 1.88227 | 1.41266 | 62.639614 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.006 | 1.8 | 1.755 / 52.32 | element 1, asphere |
| 2 | -22.9843 | d2 | air | asphere |
| 3 | 14.2132 | 3.6 | 1.51633 / 64.14 | element 2, asphere |
| 4 | -51.3575 | d4 | air |  |
| 5 | -46.5658 | 3 | 1.80518 / 25.42 | element 3, asphere |
| 6 | -291.8552 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 20.5143 | 4 | 1.497 / 81.54 | element 4 |
| 9 | -264.7711 | d9 | air | asphere |
| 10 | -19.2167 | 2.55 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -14.1563 | 1.5 | air |  |
| 12 | -9.9072 | 1.2 | 1.7725 / 49.6 | element 6, asphere |
| 13 | -52.5574 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1528E-05 | 6.7714E-07 | 1.8698E-08 | -2.2979E-10 |
| 2 | 0 | 2.0922E-07 | 8.0082E-07 | 1.045E-08 | -1.5194E-10 |
| 3 | 0 | 2.101E-05 | 8.1352E-07 | -1.7738E-08 | 2.2732E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | 9.0155E-05 | 3.0648E-06 | -1.7431E-07 | 4.0297E-09 |
| 10 | 0.4858 | -4.0146E-06 | 1.3249E-06 | -4.9357E-08 | 4.6993E-10 |
| 12 | 0 | 6.6916E-05 | -4.4638E-07 | 3.2423E-08 | -1.2494E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.059 | mm | 0.152 | printed | lens table of Example 23 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.198 | mm | 0.0368 | printed | lens table of Example 23 in text.md |
| f_2 | focal length | position 2 | 63.05 | mm | 0.252 | printed | lens table of Example 23 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.175 | mm | 0.133 | printed | lens table of Example 23 in text.md |
| f_3 | focal length | position 3 | 102.244 | mm | 0.409 | printed | lens table of Example 23 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.636 | mm | 0.251 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
