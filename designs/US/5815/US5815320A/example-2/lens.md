# Zoom lens, 10 elements, 39.14 to 106.8 mm, f/4.04 to 8.28

- lens: US5815320A/example-2
- source: US5815320A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 106.8
- f_number: 4.04 to 8.28
- half_field_deg: 28.95 to 11.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 39.14 to 106.8 mm at f/4.04 to 8.28, with a half field of 28.95 to
11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.04 | 28.95 | 1.44 | 3.73 | 14.53 | 6.77964 |
| 2 | 80.01 | not given | not given | 9.27 | 6.04 | 4.12 | 35.56467 |
| 3 | 106.8 | 8.28 | 11.45 | 12.35 | 6.03 | 1.12 | 53.7251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.955 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -90.693 | 0.15 | air |  |
| 3 | 34.373 | 2.52 | 1.713 / 53.8 | element 2 |
| 4 | -92.665 | d4 | air |  |
| 5 | -23.875 | 1.2 | 1.51633 / 64.2 | element 3 |
| 6 | -21.873 | 0.53 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -16.81 | 0.8 | 1.58913 / 61.2 | element 4 |
| 9 | 27.36 | 0.81 | air |  |
| 10 | 19.858 | 2.24 | 1.80518 / 25.4 | element 5 |
| 11 | 498.43 | 1.8 | air |  |
| 12 | 25.311 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 10.594 | 5.2 | 1.58313 / 59.4 | element 7 |
| 14 | -20.834 | d14 | air | asphere |
| 15 | -24.241 | 2.8 | 1.84666 / 23.8 | element 8 |
| 16 | -17.975 | 0.28 | air |  |
| 17 | -22.927 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | -124.98 | 3.26 | air |  |
| 19 | -22.468 | 1.5 | 1.6968 / 55.5 | element 10 |
| 20 | -122.192 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 3.77729E-05 | 2.37906E-07 | -3.05853E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 80.01 | mm | 0.32 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 106.8 | mm | 0.427 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
