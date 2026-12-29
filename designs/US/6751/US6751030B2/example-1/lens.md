# Zoom lens, 9 elements, 7.47 to 36.29 mm, f/2.7

- lens: US6751030B2/example-1
- source: US6751030B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.47 to 36.29
- f_number: 2.7
- half_field_deg: 31.6 to 8.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-taking apparatus". It has
9 elements and 2 aspheric surfaces. The focal length is 7.47 to 36.29 mm at f/2.7, with a half field
of 31.6 to 8.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.47 | 2.7 | 31.6 | 1.2 | 37.1 | 4.06 | 2 | 6.407745 |
| 2 | 16.47 | 2.7 | not given | 10.92 | 15.13 | 7.91 | 4.36 | 6.410154 |
| 3 | 36.29 | 2.7 | 8.235 | 18.54 | 3.55 | 22.43 | 4.91 | 6.411713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.389 | 5.5 | 1.51633 / 64.1 | element 1 |
| 2 | -528.126 | d2 | air |  |
| 3 | 71.708 | 1.3 | 1.804 / 46.6 | element 2 |
| 4 | 11.296 | 5.5 | air |  |
| 5 | -73.005 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 27.283 | 1.7 | air |  |
| 7 | 21.795 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 103.969 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 9.786 | 2.8 | 1.72916 / 54.7 | element 5 |
| 11 | 54.605 | 0.3 | air |  |
| 12 | 12.273 | 2.4 | 1.6935 / 53.2 | element 6, asphere |
| 13 | 25.204 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 7.182 | 2.2 | air |  |
| 15 | -81.57 | 1.4 | 1.51633 / 64.1 | element 8 |
| 16 | -24.163 | d16 | air |  |
| 17 | 28 | 2 | 1.8061 / 40.7 | element 9, asphere |
| 18 | -1242.352 | d18 | air |  |
| 19 | infinity | 4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.616 | -1.849E-04 | -1.558E-06 | -2.399E-08 |
| 17 | 0.3407 | -1.954E-06 | 9.748E-08 | -3.041E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.47 | mm | 0.0299 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16.47 | mm | 0.0659 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 36.29 | mm | 0.145 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
