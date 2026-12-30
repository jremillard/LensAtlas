# Zoom lens, 9 elements, 7.46 to 36.32 mm, f/2.6

- lens: US6751030B2/example-5
- source: US6751030B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.46 to 36.32
- f_number: 2.6
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-taking apparatus". It has
9 elements and 2 aspheric surfaces. The focal length is 7.46 to 36.32 mm at f/2.6, with a half field
of 33.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.46 | 2.6 | 33.2 | 3 | 39.19 | 9.8 | 2 | 1.322783 |
| 2 | 16.45 | not given | not given | 18.82 | 19.06 | 13.15 | 2.96 | 1.324295 |
| 3 | 36.32 | not given | not given | 20.14 | 3.58 | 28.28 | 2 | 1.323441 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.266 | 6 | 1.48749 / 70.2 | element 1 |
| 2 | -734.702 | d2 | air |  |
| 3 | 76.424 | 1.3 | 1.804 / 46.6 | element 2 |
| 4 | 11.861 | 5.35 | air |  |
| 5 | -67.123 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 31.704 | 1.7 | air |  |
| 7 | 23.332 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 100.885 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 9.818 | 2.8 | 1.6968 / 55.5 | element 5 |
| 11 | 87.682 | 0.3 | air |  |
| 12 | 12.726 | 2.4 | 1.6935 / 53.2 | element 6, asphere |
| 13 | 20.514 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 7.404 | 1.8 | air |  |
| 15 | -66.106 | 1.4 | 1.51633 / 64.1 | element 8 |
| 16 | -18.575 | d16 | air |  |
| 17 | 19.325 | 2 | 1.8061 / 40.7 | element 9, asphere |
| 18 | 45.742 | d18 | air |  |
| 19 | infinity | 4 | 1.51633 / 64.2 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.5664 | -1.891E-04 | -1.7595E-06 | -1.421E-08 |
| 17 | -5.355 | 7.372E-05 | 1.514E-06 | -2.911E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.46 | mm | 0.0298 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 16.45 | mm | 0.0658 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 36.32 | mm | 0.145 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sixth-order term of surface 12 is printed as "-1.7595-6" and read as -1.7595 x 10^-6.
- The table was read by an AI from the text of the patent and traced before it was taken.
