# Zoom lens, 8 elements, 5.09 to 14.81 mm, f/2.8 to 3.6

- lens: US6456441B2/example-3
- source: US6456441B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.09 to 14.81
- f_number: 2.8 to 3.6
- half_field_deg: 32.75 to 12.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.09 to 14.81 mm at f/2.8
to 3.6, with a half field of 32.75 to 12.45 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 2.8 | 32.75 | 0.6 | 19.79 | 5.17 | 1.41 | 1.992284 |
| 2 | 6.68 | not given | not given | 2.17 | 14.28 | 6.71 | 1.61 | 1.98718 |
| 3 | 8.68 | not given | not given | 4.37 | 9.66 | 7.81 | 2.19 | 1.994051 |
| 4 | 11.4 | not given | not given | 7.42 | 5.59 | 8.62 | 3.16 | 1.995552 |
| 5 | 14.81 | 3.6 | 12.45 | 11.11 | 2.4 | 9.27 | 4.24 | 1.999879 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.435 | 2.81 | 1.51633 / 64.1 | element 1 |
| 2 | -107.755 | d2 | air |  |
| 3 | 31.111 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 11.077 | 1.97 | air |  |
| 5 | 182.858 | 0.6 | 1.7725 / 49.6 | element 3 |
| 6 | 8.472 | 2.15 | air |  |
| 7 | 11.082 | 1.76 | 1.84666 / 23.9 | element 4 |
| 8 | 23.848 | d8 | air |  |
| 9 | infinity | 1.6 | air | stop |
| 10 | 6.771 | 1.57 | 1.8061 / 40.7 | element 5, asphere |
| 11 | -136.85 | 0.2 | air |  |
| 12 | 7.031 | 1.39 | 1.6968 / 55.5 | element 6 |
| 13 | 68.747 | 0.5 | 1.84666 / 23.9 | element 7 |
| 14 | 3.997 | d14 | air |  |
| 15 | 15.333 | 1.52 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -41.507 | d16 | air |  |
| 17 | infinity | 3.12 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.6409 | 7.435E-04 | -7.7892E-06 | -1.4715E-07 | -2.8355E-10 |
| 15 | 4.2144 | -1.8509E-04 | -3.6863E-06 | 2.8349E-08 | 1.8786E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 6.68 | mm | 0.0267 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 8.68 | mm | 0.0347 | printed | Example 3 in text.md |
| f_4 | focal length | position 4 | 11.4 | mm | 0.0456 | printed | Example 3 in text.md |
| f_5 | focal length | position 5 | 14.81 | mm | 0.0592 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d8 at the short end is printed as 14.79 and taken as 19.79; then the focal
  length follows and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
