# Zoom lens, 10 elements, 5.9 to 23.6 mm, f/3.14 to 3.83

- lens: US6924938B2/example-1-lens-table-3
- source: US6924938B2
- example: Example 1 lens table 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 23.6
- f_number: 3.14 to 3.83
- half_field_deg: 36.7 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 10 elements and 2 aspheric surfaces. The focal length is 5.9 to 23.6 mm at f/3.14
to 3.83, with a half field of 36.7 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.14 | 36.7 | 1 | 15.971 | 1 | 0.997952 |
| 2 | 11.3 | not given | not given | 5.192 | 6.028 | 4.335 | 0.996685 |
| 3 | 23.6 | 3.83 | 10.6 | 14.38 | 1.064 | 5.948 | 0.996945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.366 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 14.124 | 1.967 | air |  |
| 3 | 15.11 | 4.9 | 1.72916 / 54.7 | element 2 |
| 4 | 127.637 | d4 | air |  |
| 5 | 72.676 | 0.8 | 1.883 / 40.8 | element 3, asphere |
| 6 | 6.144 | 3.409 | air |  |
| 7 | -28.791 | 0.8 | 1.497 / 81.6 | element 4 |
| 8 | 7.631 | 2.587 | 1.8061 / 33.3 | element 5 |
| 9 | 53.039 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 10.134 | 1.52 | 1.6968 / 55.5 | element 6, asphere |
| 12 | -18.621 | 1.976 | air |  |
| 13 | 12.892 | 0.8 | 1.883 / 40.8 | element 7 |
| 14 | 4.621 | 2.422 | 1.713 / 53.9 | element 8 |
| 15 | -4.926 | 0.8 | 1.6398 / 34.6 | element 9 |
| 16 | 5.519 | 5.379 | air |  |
| 17 | 8.661 | 2.373 | 1.497 / 81.6 | element 10 |
| 18 | -224.285 | d18 | air |  |
| 19 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 8.90458 | 4.51607E-05 | -9.20589E-07 | 1.90474E-08 | -1.27028E-10 |
| 11 | -0.30716 | -3.20864E-04 | -2.2305E-06 | 1.31015E-07 | -1.42853E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 11.3 | mm | 0.051 | printed | lens table of Example 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | lens table of Example 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number and half field are those that the text prints next to this table. The text gives there a
  focal length of 5.899 to 23.611 mm and gives 5.900 to 23.600 mm next to table 13: these two pairs
  are exchanged.
