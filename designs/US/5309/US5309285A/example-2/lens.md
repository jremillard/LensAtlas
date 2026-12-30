# Zoom lens, 6 elements, 39.02 to 60 mm, f/4.5 to 6.9

- lens: US5309285A/example-2
- source: US5309285A
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.02 to 60
- f_number: 4.5 to 6.9
- half_field_deg: 28.5 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 6 elements and 2 aspheric surfaces. The focal length is 39.02 to 60 mm at
f/4.5 to 6.9, with a half field of 28.5 to 19.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.02 | 4.5 | 28.5 | 9.5 | 13.87 |
| 2 | 50 | 5.8 | 23.3 | 5.5 | 25.61 |
| 3 | 60 | 6.9 | 19.8 | 3.13 | 36.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1.82 | 1.51633 / 64.1 | element 1 |
| 2 | 26.228 | 1.42 | air |  |
| 3 | -323.262 | 1.2 | 1.49186 / 57.4 | element 2 |
| 4 | 50.83 | 6.39 | air | asphere |
| 5 | 69.994 | 3.19 | 1.55963 / 61.2 | element 3 |
| 6 | -9.284 | 1.38 | 1.80518 / 25.4 | element 4 |
| 7 | -13.135 | d7 | air |  |
| 8 | -26.547 | 1.9 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -17.852 | 4.84 | air |  |
| 10 | -9.951 | 1.4 | 1.58313 / 59.4 | element 6 |
| 11 | -65.802 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.1530464E-04 | 2.6590589E-07 | 1.5997148E-08 |
| 8 | 0 | 4.4356893E-05 | 2.9611274E-07 | 2.7092752E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.02 | mm | 0.156 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.87 | mm | 0.23412 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.61 | mm | 0.3 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 36.3 | mm | 0.36 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
