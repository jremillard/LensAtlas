# Zoom lens, 7 elements, 39.33 to 111.101 mm, f/4.86 to 11.3

- lens: US6480342B1/embodiment-11
- source: US6480342B1
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 111.101
- f_number: 4.86 to 11.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 39.33 to 111.101 mm at f/4.86 to 11.3. The table gives 3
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.86 | not given | 13.16 | 9.54 |
| 2 | 70.103 | 7.88 | not given | 5.32 | 37.52 |
| 3 | 111.101 | 11.3 | not given | 1.63 | 74.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.35 | 1.8061 / 40.92 | element 1 |
| 2 | 50 | 0.15 | 1.5254 / 51.81 | element 2 |
| 3 | 75.448 | 5.81 | air | asphere |
| 4 | 78.53 | 1.6 | 1.6727 / 32.1 | element 3 |
| 5 | 25.141 | 4.26 | 1.56384 / 60.7 | element 4 |
| 6 | -14.064 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -81.768 | 2.1 | 1.52542 / 55.78 | element 5 |
| 9 | -219.349 | 1.4 | air | asphere |
| 10 | -435.411 | 3.65 | 1.58144 / 40.75 | element 6 |
| 11 | -39.792 | 4.13 | air |  |
| 12 | -10.747 | 1.55 | 1.72916 / 54.68 | element 7 |
| 13 | -42.695 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 22.136 | 1.18773E-04 | 3.52377E-07 | 3.25106E-08 | -8.02587E-10 | 1.02165E-11 |
| 9 | 0 | -6.55677E-05 | -2.79767E-07 | -1.38446E-09 | -3.26987E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 70.103 | mm | 0.28 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 111.101 | mm | 0.444 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
