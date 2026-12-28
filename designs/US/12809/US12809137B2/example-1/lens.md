# Zoom lens, 9 elements, 14.65 to 26.38 mm, f/5.15 to 6.59

- lens: US12809137B2/example-1
- source: US12809137B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.65 to 26.38
- f_number: 5.15 to 6.59
- half_field_deg: 48.7 to 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 5 aspheric surfaces. The focal length is 14.65 to 26.38 mm
at f/5.15 to 6.59, with a half field of 48.7 to 27.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.65 | 5.15 | 48.7 | 23.87 | 8.81 | 20.66 |
| 2 | 20.72 | 5.97 | 34.1 | 10.7 | 12.75 | 23.74 |
| 3 | 26.38 | 6.59 | 27.3 | 2.52 | 12.76 | 29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.6446 | 3 | 1.48749 / 70.24 | element 1 |
| 2 | -204.712 | 0.05 | air |  |
| 3 | 156.7462 | 1.0001 | 1.755 / 52.32 | element 2 |
| 4 | 13.1971 | 0.1 | 1.51876 / 54.04 | element 3 |
| 5 | 12.4255 | 6.1714 | air | asphere |
| 6 | -88.0876 | 0.6231 | 1.53409 / 55.87 | element 4, asphere |
| 7 | 97.9671 | 3.2678 | air | asphere |
| 8 | 26.5916 | 2.5 | 1.80518 / 25.42 | element 5 |
| 9 | 78.8988 | d9 | air |  |
| 10 | 34.2076 | 2.5 | 1.755 / 52.32 | element 6 |
| 11 | -43.7324 | 2.3426 | air |  |
| 12 | infinity | 0.05 | air | stop |
| 13 | 16.4283 | 1.5639 | 1.43875 / 94.66 | element 7 |
| 14 | -52.2578 | 1.8051 | air |  |
| 15 | -32.2346 | 0.4954 | 1.84666 / 23.78 | element 8 |
| 16 | 37.4243 | d16 | air |  |
| 17 | -16.5693 | 2.6591 | 1.53409 / 55.87 | element 9, asphere |
| 18 | -11.1108 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.0349758E-05 | -8.4465208E-08 | 3.3396531E-09 | -2.2208075E-11 |
| 6 | 0 | -8.5452165E-05 | 3.7294703E-06 | -2.6378718E-08 | 6.3253528E-11 |
| 7 | 0 | -6.020806E-05 | 3.6012803E-06 | -2.492283E-08 | 4.9413143E-11 |
| 17 | 0 | -2.1555952E-04 | 1.3739246E-06 | -2.056414E-07 | 6.9480074E-10 |
| 18 | 0 | -5.6523145E-05 | 4.8666335E-07 | -6.9913046E-08 | -1.6107487E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.65 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.66 | mm | 0.0826 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.72 | mm | 0.0829 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.74 | mm | 0.095 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 26.38 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
