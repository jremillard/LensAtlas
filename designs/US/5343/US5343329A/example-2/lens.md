# Zoom lens, 8 elements, 29 to 77.4 mm, f/3.6 to 8.5

- lens: US5343329A/example-2
- source: US5343329A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.4
- f_number: 3.6 to 8.5
- half_field_deg: 36.9 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 29 to 77.4 mm at f/3.6 to 8.5, with a half
field of 36.9 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.9 | 3.86 | 11.29 | 8.1 |
| 2 | 50.02 | 6 | 23 | 7.3 | 5.41 | 27.36 |
| 3 | 77.4 | 8.5 | 15.4 | 10.51 | 2.33 | 51.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.339 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 498.555 | 3.15 | air |  |
| 3 | 80.52 | 4 | 1.6968 / 55.5 | element 2 |
| 4 | -26.542 | d4 | air | asphere |
| 5 | -15.588 | 3.09 | 1.6968 / 55.5 | element 3 |
| 6 | -59.742 | 4.36 | air |  |
| 7 | 18.388 | 2.3 | 1.80518 / 25.4 | element 4 |
| 8 | 12.206 | 5.52 | 1.58913 / 61.2 | element 5 |
| 9 | -18.034 | d9 | air | asphere |
| 10 | -28.577 | 2.81 | 1.80518 / 25.4 | element 6 |
| 11 | -17.178 | 0.1 | air |  |
| 12 | -60.034 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -286.403 | 3.64 | air |  |
| 14 | -13.114 | 1.4 | 1.83481 / 42.7 | element 8 |
| 15 | -207.293 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.751511E-06 | 6.8111723E-09 | -1.0034564E-11 |
| 9 | 0 | 6.5326338E-05 | 2.6245822E-07 | -2.0965611E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1 | mm | 0.174 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50.02 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.36 | mm | 0.30012 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.11 | mm | 0.4644 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
