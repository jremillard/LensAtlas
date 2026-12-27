# Camera lens, 4 elements, 2.642 mm, f/2.96

- lens: US8199416B2/example-8
- source: US8199416B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 4
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.642
- f_number: 2.96
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 2.642 mm at f/2.96.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.3529 | 2.4175 | 1.5362 / 56 | element 1, conic |
| 2 | -3.0059 | 1.2222 | air | conic |
| 3 | infinity | 0.175 | air | stop |
| 4 | -152.2296 | 1.2597 | 1.59143 / 61.2 | element 2, conic |
| 5 | -1.2822 | 0.4067 | air | conic |
| 6 | -0.6707 | 0.35 | 1.63813 / 23.2 | element 3, conic |
| 7 | -1.147 | 0.5266 | air | conic |
| 8 | 1.6644 | 0.7541 | 1.5362 / 56 | element 4, conic |
| 9 | 2.1532 | 0.7592 | air | conic |
| 10 | infinity | 0.5 | 1.51825 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.26286288 |
| 2 | -6.1881161 |
| 4 | -76177227000000 |
| 5 | -2.2060153 |
| 6 | -1.1826928 |
| 7 | -0.2643017 |
| 8 | 0.43097689 |
| 9 | -3.2329182 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.642 | mm | 0.0106 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
