# Zoom lens, 12 elements, 7.01 to 42.04 mm, f/3.1 to 4.31

- lens: US7982970B2/example-4
- source: US7982970B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.01 to 42.04
- f_number: 3.1 to 4.31
- half_field_deg: 28.9 to 5.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 7.01 to 42.04 mm at f/3.1
to 4.31, with a half field of 28.9 to 5.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.01 | 3.1 | 28.9 | 0.6 | 10.34 | 14.11 | 12.69 | 4.59 |
| 2 | 20.03 | 3.9 | 11 | 6.72 | 4.22 | 4.62 | 20.48 | 6.28 |
| 3 | 42.04 | 4.31 | 5.27 | 10.65 | 0.3 | 1.8 | 25.17 | 4.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 40.005 | 1.2 | 1.84666 / 23.8 | element 1 |
| 3 | 21.097 | 4.57 | 1.59201 / 67 | element 2 |
| 4 | -1426.25 | 0.05 | air |  |
| 5 | 21.443 | 3.07 | 1.7725 / 49.6 | element 3 |
| 6 | 100.957 | d6 | air |  |
| 7 | 123.947 | 0.7 | 1.883 / 40.8 | element 4 |
| 8 | 8.597 | 3.15 | air |  |
| 9 | -14.986 | 0.55 | 1.883 / 40.8 | element 5 |
| 10 | 28.647 | 0.67 | air |  |
| 11 | 24.004 | 2.23 | 2.14352 / 17.8 | element 6, asphere |
| 12 | -128.21 | d12 | air |  |
| 13 | infinity | 8.5 | 1.834 / 37.2 |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.75 | air |  |
| 16 | infinity | -0.75 | air |  |
| 17 | 7.916 | 2.91 | 1.6935 / 53.2 | element 7, asphere |
| 18 | -90.395 | 0.57 | air |  |
| 19 | infinity | 0.59 | air |  |
| 20 | -237.2 | 0.7 | 1.8061 / 33.3 | element 8 |
| 21 | 7.398 | 1.52 | air |  |
| 22 | infinity | 2.25 | air |  |
| 23 | 14.747 | 2.11 | 1.497 / 81.6 | element 9, asphere |
| 24 | -24.75 | d24 | air |  |
| 25 | 18.8 | 4 | 1.6935 / 53.2 | element 10, asphere |
| 26 | -18.431 | 0.6 | 1.76182 / 26.5 | element 11 |
| 27 | 694.626 | d27 | air |  |
| 28 | 115 | 0.81 | 1.51633 / 64.1 | element 12 |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 0.4 | air |  |
| 31 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 32 | infinity | 1.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.375709 | -6.87536E-07 | -2.74594E-07 | -3.34517E-09 | 5.46744E-11 |
| 17 | -0.319546 | -3.44312E-05 | -5.38007E-07 | 3.09698E-09 | 0 |
| 23 | -1.71905 | -3.34666E-05 | 2.77369E-06 | -2.66243E-07 | 9.10758E-09 |
| 25 | -0.0990052 | 1.19499E-05 | 3.10778E-07 | -6.88274E-09 | 7.59089E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.01 | mm | 0.028 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.11 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 20.03 | mm | 0.0801 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.11 | mm | 0.01 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 42.04 | mm | 0.168 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.11 | mm | 0.021 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- In the text the values of A6 stand one line below their labels.
