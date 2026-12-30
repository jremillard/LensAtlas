# Zoom lens, 3 elements, 3.6 to 7.2 mm, f/2.8 to 4.18

- lens: US7446948B2/example-3
- source: US7446948B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 7.2
- f_number: 2.8 to 4.18
- half_field_deg: 34.8 to 17.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging system using
the same". It has 3 elements and 5 aspheric surfaces. The focal length is 3.6 to 7.2 mm at f/2.8 to
4.18, with a half field of 34.8 to 17.37 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 3.6 | 2.8 | 34.8 | 3.17 | 0.21 | 2.98 |
| 2 | 6.22 | 3.86 | 19.46 | 1.36 | 0.11 | 4.89 |
| 3 | 7.2 | 4.18 | 17.37 | 0.88 | 0.15 | 5.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.653 | 0.5 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 2.807 | d2 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.898 | 1.14 | 1.58313 / 59.38 | element 2, asphere |
| 5 | -2.872 | d5 | air | asphere |
| 6 | 32.126 | 0.5 | 1.60687 / 27.03 | element 3 |
| 7 | 1.973 | d7 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -0.044751 | 0.0044143 | 0.00070371 |
| 2 | 0 | -0.054025 | 0.0050229 | 0.0019408 |
| 4 | -1.227 | 0.0097027 | 0.014144 |  |
| 5 | 0 | 0.065584 | -0.0040609 | 0.0052558 |
| 7 | 2.0411 | -0.085633 | 0.030959 | -0.029048 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.22 | mm | 0.0249 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.2 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
