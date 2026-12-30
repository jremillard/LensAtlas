# Zoom lens, 10 elements, 3.698 to 52.326 mm, f/1.858 to 3.061

- lens: US6542312B1/example-4
- source: US6542312B1
- example: Example 4, tables 28 to 30, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.698 to 52.326
- f_number: 1.858 to 3.061
- half_field_deg: 30.336 to 2.233
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
using the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.698 to 52.326 mm
at f/1.858 to 3.061, with a half field of 30.336 to 2.233 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.698 | 2000 | 1.858 | 30.336 | 0.6 | 14.98 | 7.491 | 1.009 | 4.391115 |
| 2 | 22.952 | 2000 | 2.268 | 4.975 | 11.258 | 4.322 | 1.723 | 6.777 | 4.390749 |
| 3 | 52.326 | 2000 | 3.061 | 2.233 | 13.722 | 1.858 | 5.79 | 2.71 | 4.391007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.088 | 0.7 | 1.80518 / 25.5 | element 1 |
| 2 | 15.861 | 4.2 | 1.60311 / 60.7 | element 2 |
| 3 | -169.488 | 0.15 | air |  |
| 4 | 14.758 | 2.45 | 1.6968 / 55.6 | element 3 |
| 5 | 46.48 | d5 | air |  |
| 6 | 48.342 | 0.5 | 1.806 / 40.7 | element 4 |
| 7 | 3.931 | 2.02 | air |  |
| 8 | -6.559 | 0.55 | 1.66547 / 55.2 | element 5 |
| 9 | 4.179 | 1.9 | 1.80518 / 25.5 | element 6 |
| 10 | -450 | d10 | air |  |
| 11 | 6.944 | 3.5 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -11.03 | 1.35 | air | asphere |
| 13 | -8.593 | 0.5 | 1.76182 / 26.5 | element 8 |
| 14 | 12.115 | 0.61 | air |  |
| 15 | -486.326 | 2 | 1.51633 / 64.1 | element 9 |
| 16 | -6.997 | d16 | air |  |
| 17 | 8.848 | 1.9 | 1.5145 / 63.1 | element 10, asphere |
| 18 | -486.662 | d18 | air |  |
| 19 | infinity | 2.6 | 1.51633 / 64.1 | filters and cover as one block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.60285 | 3.26669E-04 | -1.36801E-06 | 2.37367E-07 |
| 12 | -1.9373 | 2.49392E-04 | -3.98746E-06 | 1.42772E-07 |
| 17 | -0.523866 | 1.57946E-05 | -1.12795E-06 | -4.55207E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.698 | mm | 0.0148 | printed | Example 4, tables 28 to 30, in text.md |
| f_2 | focal length | position 2 | 22.952 | mm | 0.0918 | printed | Example 4, tables 28 to 30, in text.md |
| f_3 | focal length | position 3 | 52.326 | mm | 0.209 | printed | Example 4, tables 28 to 30, in text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 16 | 13.068 | mm | 0.02 | printed | below the tables of example 4 in text.md |
| f_group4 | focal length of group 4 | surfaces 17 to 18 | 16.912 | mm | 0.02 | printed | below the tables of example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- Groups 1 and 2 are taken from table 1, as the text says. Their spaces d5 and d10 are not in the
  table of this example; those of example 1 give the printed focal lengths and a fixed image.
- The table was read by an AI from the text of the patent and traced before it was taken.
