# Zoom lens, 5 elements, 36.122 to 67.4 mm, f/4.66 to 7.04

- lens: US6064531A/example-3
- source: US6064531A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.122 to 67.4
- f_number: 4.66 to 7.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 36.122 to 67.4 mm at f/4.66 to 7.04. The table gives 2
positions.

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
| 1 | 36.122 | 4.662 | not given | 3.04211 | 10.878446 | 11.908139 |
| 2 | 67.4 | 7.041 | not given | 11.8365 | 2 | 37.184235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5303 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 10.9579 | 3.1 | 1.72916 / 54.68 | element 2 |
| 3 | 20.45408 | d3 | air |  |
| 4 | infinity | 3.4663 | air | stop |
| 5 | -7.4076 | 1.3226 | 1.58144 / 40.77 | element 3 |
| 6 | -11.3081 | 0.1 | air |  |
| 7 | -184.6695 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -9.425 | d8 | air | asphere |
| 9 | -14.5946 | 1.9 | 1.52542 / 55.78 | element 5, asphere |
| 10 | 2248.829 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.2679E-04 | 1.4227E-06 | -3.1003E-08 | 7.1751E-10 |
| 9 | 0 | 7.1202E-05 | 3.8413E-07 | -5.2544E-09 | 2.7189E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.122 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.914 | mm | 0.0477 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 67.4 | mm | 0.27 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.204 | mm | 0.149 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
