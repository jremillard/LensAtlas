# Zoom lens, 13 elements, 1 to 7.6 mm, f/1.45 to 1.8

- lens: US5341243A/example-4
- source: US5341243A
- example: Example 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.45 to 1.8
- half_field_deg: 22.95 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 13
elements and 1 aspheric surface. The focal length is 1 to 7.6 mm at f/1.45 to 1.8, with a half field
of 22.95 to 3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 22.95 | 0.21 | 2.65 | 1.17 | 1.930613 |
| 2 | 2.58 | 1.52 | 9.35 | 2.69 | 1.3 | 1.01 | 2.089587 |
| 3 | 7.6 | 1.8 | 3.2 | 4.35 | 0.4 | 1.61 | 1.485029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.079 | 0.226 | 1.80518 / 25.4 | element 1 |
| 2 | 4.786 | 0.905 | 1.51633 / 64.1 | element 2 |
| 3 | -33.682 | 0.037 | air |  |
| 4 | 4.638 | 0.641 | 1.65844 / 50.9 | element 3 |
| 5 | 20.641 | d5 | air |  |
| 6 | 9.579 | 0.132 | 1.8061 / 40.9 | element 4 |
| 7 | 1.124 | 0.455 | air |  |
| 8 | -1.667 | 0.132 | 1.51742 / 52.4 | element 5 |
| 9 | 1.667 | 0.396 | 1.80518 / 25.4 | element 6 |
| 10 | -8.681 | d10 | air |  |
| 11 | infinity | 0.283 | air | stop |
| 12 | 2.156 | 0.132 | 1.80518 / 25.4 | element 7 |
| 13 | 1.626 | 0.247 | air |  |
| 14 | 1.4703 | 0.415 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 2.288 | d15 | air |  |
| 16 | 7.57 | 0.132 | 1.84666 / 23.9 | element 9 |
| 17 | 2.883 | 0.185 | air |  |
| 18 | 14.84 | 0.603 | 1.51633 / 64.1 | element 10 |
| 19 | -2.613 | 0.028 | air |  |
| 20 | 3.064 | 0.83 | 1.60311 / 60.7 | element 11 |
| 21 | -2.766 | 0.132 | 1.84666 / 23.9 | element 12 |
| 22 | -3.696 | 0.566 | air |  |
| 23 | infinity | 0.754 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -3.507E-02 | 5.3129E-03 | -8.9712E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 2.58 | mm | 0.0103 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a full field of 94.9 degrees at the short end. It is read as 45.9, half of it
  22.95: that gives the same image height as the two other positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
