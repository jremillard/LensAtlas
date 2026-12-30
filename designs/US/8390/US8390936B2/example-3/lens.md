# Zoom lens, 11 elements, 6.48 to 74.82 mm, f/2 to 3.5

- lens: US8390936B2/example-3
- source: US8390936B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 74.82
- f_number: 2 to 3.5
- half_field_deg: 29.06 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 11 elements and one aspheric surface. The focal length is 6.48 to 74.82 mm at
f/2 to 3.5, with a half field of 29.06 to 2.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.48 | 2 | 29.06 | 0.8 | 24.46 | 9.2 | 1.16 | 1.79 | 10.1 |
| 2 | 19.86 | 2.9 | 10.28 | 14.54 | 8.43 | 6.47 | 2.61 | 2.71 | 13.25 |
| 3 | 74.82 | 3.5 | 2.75 | 26.06 | 3 | 1.62 | 4.29 | 9.78 | 5.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.915 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 37.905 | 4.99 | 1.497 / 81.5 | element 2 |
| 3 | -113.17 | 0.2 | air |  |
| 4 | 28.084 | 3.16 | 1.6968 / 55.5 | element 3 |
| 5 | 67.192 | d5 | air |  |
| 6 | 52.399 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 12.495 | 4.3 | air |  |
| 8 | -24.582 | 0.75 | 1.60311 / 60.6 | element 5 |
| 9 | 12.239 | 1.68 | air |  |
| 10 | 15.234 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 32.149 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 9.641 | 3.33 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 69.685 | 3.91 | air |  |
| 15 | 15.555 | 0.7 | 2.105 / 17.2 | element 8 |
| 16 | 8.975 | 1.23 | air |  |
| 17 | 42.529 | 1.42 | 1.84666 / 23.8 | element 9 |
| 18 | -326.495 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 15.442 | 0.8 | 1.84666 / 23.8 | element 10 |
| 21 | 9.959 | 2.83 | 1.804 / 46.6 | element 11 |
| 22 | 568.997 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.0569 | -8.59213E-05 | 1.94658E-04 | -1.01902E-04 | 3.70503E-05 | -6.93498E-06 | 5.70955E-07 | -1.88292E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.26 | mm | 0.049 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.86 | mm | 0.0794 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.41 | mm | 0.0616 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 74.82 | mm | 0.299 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.13 | mm | 0.0374 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
