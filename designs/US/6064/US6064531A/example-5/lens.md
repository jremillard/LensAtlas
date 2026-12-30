# Zoom lens, 5 elements, 39.402 to 87.211 mm, f/4.66 to 7.04

- lens: US6064531A/example-5
- source: US6064531A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.402 to 87.211
- f_number: 4.66 to 7.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.402 to 87.211 mm at f/4.66 to 7.04. The table gives 2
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
| 1 | 39.402 | 4.662 | not given | 4.79207 | 16.29675 | 10.042155 |
| 2 | 87.211 | 7.041 | not given | 19.06592 | 2 | 44.938729 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0847 | 2.6 | 1.72916 / 54.68 | element 1 |
| 2 | 65.8892 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 31.9528 | d3 | air |  |
| 4 | infinity | 3.1795 | air | stop |
| 5 | -8.1925 | 1.4736 | 1.762 / 40.1 | element 3 |
| 6 | -11.2501 | 0.1 | air |  |
| 7 | -62.539 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -10.5993 | d8 | air | asphere |
| 9 | -17.6422 | 1.9 | 1.52542 / 55.78 | element 5, asphere |
| 10 | 358.3052 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.8623E-05 | 2.0354E-07 | 2.9005E-10 | 1.9184E-10 |
| 9 | 0 | 3.2557E-05 | 4.1676E-07 | -3.9523E-09 | 1.263E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.402 | mm | 0.158 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.042 | mm | 0.0402 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 87.211 | mm | 0.349 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.938 | mm | 0.18 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
