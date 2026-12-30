# Zoom lens, 9 elements, 25.89 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-5
- source: US5280390A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.89 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 39.3 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 25.89 to 48.7 mm at f/3.9 to 7.3, with a half field of 39.3
to 24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.0275 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.89 | 3.9 | 39.3 | 9.055 | 8.636574 |
| 2 | 48.7 | 7.3 | 24.3 | 1.966 | 37.095003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 267.611 | 1.4 | 1.834 / 37.2 | element 1 |
| 2 | 11.866 | 3.593 | air |  |
| 3 | -110 | 1.7 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -71.552 | 0.15 | air |  |
| 5 | 15.058 | 3.155 | 1.71736 / 29.5 | element 3 |
| 6 | 122.688 | 5.263 | air |  |
| 7 | 22.977 | 3.703 | 1.48749 / 70.2 | element 4 |
| 8 | -9.368 | 1.37 | 1.84666 / 23.8 | element 5 |
| 9 | -15.225 | 2.055 | air |  |
| 10 | -28.531 | 1.4 | 1.58913 / 61.2 | element 6 |
| 11 | -19.623 | d11 | air | asphere |
| 12 | -19.123 | 2.495 | 1.80518 / 25.4 | element 7 |
| 13 | -13.406 | 2.978 | air |  |
| 14 | -12.383 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -17.214 | 1.757 | air |  |
| 16 | -12.197 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -44.061 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.1941806E-05 | 1.0516664E-07 | -3.0873586E-09 |
| 11 | 0 | 5.1933004E-05 | 8.5697682E-07 | -9.3661558E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.89 | mm | 0.104 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.64 | mm | 0.0346 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.1 | mm | 0.148 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the cemented lens and the positive lens of the second half
  of the first group.
