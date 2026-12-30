# Zoom lens, 10 elements, 3.647 to 51.317 mm, f/1.856 to 2.996

- lens: US6542312B1/example-5
- source: US6542312B1
- example: Example 5, tables 36 to 38, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.647 to 51.317
- f_number: 1.856 to 2.996
- half_field_deg: 30.798 to 2.279
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
using the same". It has 10 elements and 2 aspheric surfaces. The focal length is 3.647 to 51.317 mm
at f/1.856 to 2.996, with a half field of 30.798 to 2.279 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.647 | 2000 | 1.856 | 30.798 | 0.6 | 14.98 | 7.99 | 1.01 | 3.975385 |
| 2 | 21.845 | 2000 | 2.155 | 5.229 | 11.258 | 4.322 | 1.958 | 7.042 | 3.977391 |
| 3 | 51.317 | 2000 | 2.996 | 2.279 | 13.722 | 1.858 | 6.114 | 2.886 | 3.975743 |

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
| 11 | 9.022 | 2.8 | 1.5145 / 63.1 | element 7, asphere |
| 12 | -11.574 | 2.09 | air |  |
| 13 | -14.5 | 0.8 | 1.7552 / 27.5 | element 8 |
| 14 | 9.153 | 3.3 | 1.53358 / 51.6 | element 9 |
| 15 | -9.134 | d15 | air |  |
| 16 | 9.8 | 1.8 | 1.5145 / 63.1 | element 10, asphere |
| 17 | 211.668 | d17 | air |  |
| 18 | infinity | 2.6 | 1.51633 / 64.1 | filters and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1.4604 | -3.08974E-04 | 1.31629E-06 |
| 16 | -0.257376 | -9.44773E-05 | 2.49141E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.647 | mm | 0.0146 | printed | Example 5, tables 36 to 38, in text.md |
| f_2 | focal length | position 2 | 21.845 | mm | 0.0874 | printed | Example 5, tables 36 to 38, in text.md |
| f_3 | focal length | position 3 | 51.317 | mm | 0.205 | printed | Example 5, tables 36 to 38, in text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 15 | 12.845 | mm | 0.02 | printed | below the tables of example 5 in text.md |
| f_group4 | focal length of group 4 | surfaces 16 to 17 | 19.912 | mm | 0.02 | printed | below the tables of example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- Groups 1 and 2 are taken from table 1, as the text says. Their spaces d5 and d10 are not in the
  table of this example; those of example 1 give the printed focal lengths and a fixed image.
- The table was read by an AI from the text of the patent and traced before it was taken.
