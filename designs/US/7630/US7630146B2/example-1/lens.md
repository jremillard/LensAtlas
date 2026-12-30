# Zoom lens, 5 elements, 7.51 to 21.62 mm, f/3.71 to 6

- lens: US7630146B2/example-1
- source: US7630146B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.71 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens and image pickup apparatus
equipped with same". It has 5 elements and 4 aspheric surfaces. The focal length is 7.51 to 21.62 mm
at f/3.71 to 6. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 |
|---|---|---|---|---|---|
| 1 | 7.51 | 3.71 | not given | 16.38 | 8.43 |
| 2 | 13.5 | 4.68 | not given | 5.92 | 11.84 |
| 3 | 21.62 | 6 | not given | 1 | 16.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.595 | 0.7 | 1.755 / 52.32 | element 1, asphere |
| 2 | 13.016 | 1.03 | 1.63494 / 23.22 | element 2 |
| 3 | 100 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 6.133 | 2 | 1.8061 / 40.73 | element 3, asphere |
| 6 | -8.787 | 0.7 | 1.84666 / 23.78 | element 4 |
| 7 | 18.518 | 2.1 | 1.497 / 81.54 | element 5 |
| 8 | 25.852 | 0.74 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.30733E-04 | 8.047E-05 | -2.41468E-06 | 2.49221E-08 |
| 3 | 0 | -9.01978E-04 | 1.35944E-04 | -4.48134E-06 | 5.17594E-08 |
| 5 | -7.388 | 3.77081E-03 | -6.67603E-05 | -2.2417E-05 | 2.92987E-06 |
| 8 | -100 | 2.87287E-03 | 3.9001E-04 | -9.58675E-05 | 1.09405E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.76 | mm | 0.043 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.16 | mm | 0.0566 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.77 | mm | 0.0751 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
