# Zoom lens, 5 elements, 39.124 to 87.234 mm, f/4.63 to 7.55

- lens: US6236522B1/example-6
- source: US6236522B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.124 to 87.234
- f_number: 4.63 to 7.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 39.124 to 87.234 mm at f/4.63 to 7.55. The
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
| 1 | 39.124 | 4.635 | not given | 2.872 | 16.151 | 8.986322 |
| 2 | 58.42 | 5.901 | not given | 11.173 | 7.942 | 23.461725 |
| 3 | 87.234 | 7.553 | not given | 17.729 | 1.2 | 43.907271 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8064 | 3.2 | 1.72916 / 54.68 | element 1 |
| 2 | 74.5403 | 1.7 | 1.84666 / 23.78 | element 2 |
| 3 | 33.0858 | d3 | air |  |
| 4 | infinity | 4.5975 | air | stop |
| 5 | -7.2916 | 1.2486 | 1.58144 / 40.75 | element 3 |
| 6 | -8.4523 | 0.1249 | air |  |
| 7 | -78.6267 | 4.6873 | 1.43875 / 94.99 | element 4 |
| 8 | -12.2356 | d8 | air | asphere |
| 9 | -16.8756 | 1.8 | 1.497 / 81.54 | element 5, asphere |
| 10 | 379.8252 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.2791 | 6.7129E-05 | 1.093E-06 | -1.2672E-08 | 1.6877E-10 |
| 9 | 0.4982 | 3.9791E-05 | 6.2207E-07 | -4.6373E-09 | 1.891E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.124 | mm | 0.156 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.987 | mm | 0.0359 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 58.42 | mm | 0.234 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.463 | mm | 0.0939 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 87.234 | mm | 0.349 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.907 | mm | 0.176 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
