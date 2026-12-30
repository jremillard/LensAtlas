# Zoom lens, 12 elements, 1 to 7.6 mm, f/2.05 to 2.75

- lens: US5341243A/example-5
- source: US5341243A
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 2.05 to 2.75
- half_field_deg: 22.95 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and 1 aspheric surface. The focal length is 1 to 7.6 mm at f/2.05 to 2.75, with a half
field of 22.95 to 3.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 22.95 | 0.2 | 2.25 | 1.71 | 1.919493 |
| 2 | 2.58 | 2.14 | 9.35 | 2.5 | 1.13 | 1.5 | 2.132968 |
| 3 | 7.6 | 2.75 | 3.2 | 4.04 | 0.39 | 2.15 | 1.482403 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.329 | 0.207 | 1.80518 / 25.4 | element 1 |
| 2 | 4.462 | 0.905 | 1.51633 / 64.1 | element 2 |
| 3 | -19.331 | 0.037 | air |  |
| 4 | 4.131 | 0.641 | 1.65844 / 50.9 | element 3 |
| 5 | 18.94 | d5 | air |  |
| 6 | 7.189 | 0.132 | 1.8061 / 40.9 | element 4 |
| 7 | 0.905 | 0.38 | air |  |
| 8 | -1.352 | 0.132 | 1.51742 / 52.4 | element 5 |
| 9 | 1.352 | 0.396 | 1.80518 / 25.4 | element 6 |
| 10 | -6.198 | d10 | air |  |
| 11 | infinity | 0.283 | air | stop |
| 12 | 1.5581 | 0.377 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 1.851 | d13 | air |  |
| 14 | 5.722 | 0.132 | 1.84666 / 23.9 | element 8 |
| 15 | 2.771 | 0.13 | air |  |
| 16 | 18.607 | 0.396 | 1.51633 / 64.1 | element 9 |
| 17 | -3.162 | 0.028 | air |  |
| 18 | 2.6 | 0.773 | 1.60311 / 60.7 | element 10 |
| 19 | -2.015 | 0.132 | 1.84666 / 23.9 | element 11 |
| 20 | -3.283 | 0.566 | air |  |
| 21 | infinity | 0.754 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.8641E-02 | -7.529E-03 | 2.5511E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 2.58 | mm | 0.0103 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a full field of 94.9 degrees at the short end. It is read as 45.9, half of it
  22.95: that gives the same image height as the two other positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
