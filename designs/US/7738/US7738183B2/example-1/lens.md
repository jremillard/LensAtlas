# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97

- lens: US7738183B2/example-1
- source: US7738183B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.56 to 5.97
- half_field_deg: 32.76 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm at f/2.56
to 5.97, with a half field of 32.76 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.55697 | 32.7568 | 20.76316 | 3.36712 | 5.05574 | 0.50213 |
| 2 | 12.67555 | 4.12754 | 13.3905 | 5.31168 | 14.08205 | 4.58519 | 0.504654 |
| 3 | 21.6 | 5.97401 | 7.9527 | 1.81031 | 25.66548 | 3.24514 | 0.510216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.325 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 5.353 | 2.69 | air | asphere |
| 3 | 9.464 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 15.89 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 9.634 | 1.5 | 1.48749 / 70.2 | element 3 |
| 7 | 40.425 | 0.1 | air |  |
| 8 | 6.412 | 2.5 | 1.83 / 59 | element 4, asphere |
| 9 | -25.348 | 0.85 | 1.8061 / 33.3 | element 5 |
| 10 | 4.64 | 0.7 | air |  |
| 11 | 19.974 | 1.3 | 1.531717 / 48.8 | element 6 |
| 12 | -18.865 | d12 | air |  |
| 13 | 22.455 | 1.2 | 1.83 / 59 | element 7 |
| 14 | -216.299 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.66903 | 8.82464E-04 | 8.8309E-07 | -5.66131E-08 | 1.40747E-09 |
| 8 | -0.296947 | -3.00436E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.21523 | mm | 0.0249 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.67555 | mm | 0.0507 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.74468 | mm | 0.023 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.40463 | mm | 0.0176 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
