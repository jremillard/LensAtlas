# Zoom lens, 5 elements, 39.14 to 87.301 mm, f/4.63 to 7.21

- lens: US6236522B1/example-2
- source: US6236522B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 87.301
- f_number: 4.63 to 7.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 3 aspheric surfaces. The focal length is 39.14 to 87.301 mm at f/4.63 to 7.21. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.635 | not given | 4 | 17.15 | 8.832858 |
| 2 | 58.45 | 5.75 | not given | 12.717 | 8.42 | 23.429843 |
| 3 | 87.301 | 7.211 | not given | 19.382 | 1.2 | 44.251861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3675 | 3.5 | 1.72916 / 54.68 | element 1 |
| 2 | 73.3237 | 1.5 | 1.84666 / 23.78 | element 2 |
| 3 | 32.3602 | d3 | air |  |
| 4 | infinity | 2 | air | stop |
| 5 | -11.2363 | 1.5 | 1.58144 / 40.75 | element 3 |
| 6 | -14.0144 | 0.3 | air |  |
| 7 | -22.6853 | 3.8 | 1.34 / 90 | element 4, asphere |
| 8 | -7.6659 | d8 | air | asphere |
| 9 | -13.3235 | 1.8 | 1.34 / 90 | element 5, asphere |
| 10 | 84.8594 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.3537E-04 | -7.1921E-06 | -3.9969E-07 | 0 |
| 8 | 0.6339 | 8.62E-05 | 6.0057E-06 | -3.1004E-07 | 8.583E-09 |
| 9 | 0.0903 | 5.9736E-05 | 1.2568E-06 | -1.1661E-08 | 5.3122E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.833 | mm | 0.0353 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 58.45 | mm | 0.234 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.43 | mm | 0.0937 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 87.301 | mm | 0.349 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.253 | mm | 0.177 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
