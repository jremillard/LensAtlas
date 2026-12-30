# Zoom lens, 10 elements, 3.88 to 49.1 mm, f/3.6 to 5.54

- lens: US7995286B2/example-4
- source: US7995286B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.88 to 49.1
- f_number: 3.6 to 5.54
- half_field_deg: 40.66 to 20.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.88 to 49.1 mm
at f/3.6 to 5.54, with a half field of 40.66 to 20.33 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 3.6 | 40.66 | 0.65 | 15.18 | 5.42 | 4 |
| 2 | 5.97 | 4.22 | 20.33 | 0.76 | 8.86 | 7.42 | 5.33 |
| 3 | 7.39 | 4.53 | 20.33 | 2.28 | 7.2 | 8.72 | 5.78 |
| 4 | 22.6 | 4.96 | 10.165 | 16.03 | 2.26 | 8.76 | 9.04 |
| 5 | 49.1 | 5.54 | 20.33 | 21.64 | 0.5 | 14.65 | 3.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.471 | 0.85 | 1.92286 / 18.9 | element 1 |
| 2 | 24.964 | 2.7 | 1.6968 / 55.5 | element 2 |
| 3 | 163.91 | 0.15 | air |  |
| 4 | 24.17 | 1.9 | 1.7725 / 49.6 | element 3 |
| 5 | 53.557 | d5 | air |  |
| 6 | -646.504 | 0.8 | 1.84862 / 40 | element 4, asphere |
| 7 | 4.458 | 2.9 | air | asphere |
| 8 | -35.999 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 17.99 | 0.18 | air |  |
| 10 | 10.616 | 1.3 | 1.94595 / 18 | element 6 |
| 11 | 110.906 | d11 | air |  |
| 12 | infinity | -0.2 | air |  |
| 13 | 7.706 | 1.2 | 1.76753 / 49.3 | element 7, asphere |
| 14 | -31.715 | 1.85 | air |  |
| 15 | 17.874 | 0.5 | 1.94595 / 18 | element 8 |
| 16 | 6.536 | 0.66 | air |  |
| 17 | -32.501 | 0.9 | 1.497 / 81.5 | element 9 |
| 18 | -7.036 | -0.1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 16.818 | 1.4 | 1.55 / 71.2 | element 10, asphere |
| 21 | -60.312 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 2.46822E-09 | -1.14897E-11 |
| 7 | -2.32957 | 2.70445E-03 | -3.21252E-05 | 1.26503E-06 | 0 |
| 13 | -3.02657 | 2.47255E-04 | 4.06654E-06 | -1.78084E-06 | 0 |
| 20 | 3.84639 | -4.80594E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.03 | mm | 0.0201 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.97 | mm | 0.0239 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.36 | mm | 0.0254 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.39 | mm | 0.0296 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 22.6 | mm | 0.0904 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.07 | mm | 0.0403 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 49.1 | mm | 0.196 | printed | lens table of Example 4 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.93 | mm | 0.0246 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
