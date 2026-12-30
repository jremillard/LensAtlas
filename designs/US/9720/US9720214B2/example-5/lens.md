# Zoom lens, 14 elements, 46.033 to 244.108 mm, f/4.503 to 5.803

- lens: US9720214B2/example-5
- source: US9720214B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.033 to 244.108
- f_number: 4.503 to 5.803
- half_field_deg: 13.221 to 2.537
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 14 elements and 3 aspheric surfaces. The focal length is 46.033 to
244.108 mm at f/4.503 to 5.803, with a half field of 13.221 to 2.537 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 46.033 | 4.503 | 13.221 | 2.013 | 26.246 | 14.518 | 22.500551 |
| 2 | 101.564 | 5.065 | 6.078 | 42.899 | 7.048 | 11.301 | 20.462672 |
| 3 | 244.108 | 5.803 | 2.537 | 57.958 | 2.761 | 2 | 53.560449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.116 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 61.624 | 5.231 | 1.497 / 81.61 | element 2 |
| 3 | -1938.821 | 0.2 | air |  |
| 4 | 58.96 | 3.87 | 1.497 / 81.61 | element 3 |
| 5 | 163.299 | d5 | air |  |
| 6 | 999.055 | 0.8 | 1.83481 / 42.72 | element 4 |
| 7 | 18.967 | 3.145 | air |  |
| 8 | 21.882 | 2.102 | 1.92286 / 20.88 | element 5 |
| 9 | 36.63 | d9 | air |  |
| 10 | infinity | 3.341 | air | stop |
| 11 | -81.059 | 0.81 | 1.8061 / 33.27 | element 6 |
| 12 | 15.858 | 2.642 | 1.84666 / 23.78 | element 7 |
| 13 | 59.248 | 2 | air |  |
| 14 | 17.551 | 4 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -135.234 | 2.177 | air | asphere |
| 16 | 57.71 | 0.8 | 1.91082 / 35.25 | element 9 |
| 17 | 14.854 | 4.01 | 1.497 / 81.61 | element 10 |
| 18 | -77.181 | 0.811 | air |  |
| 19 | 40.057 | 3.298 | 1.497 / 81.61 | element 11 |
| 20 | -26.913 | d20 | air |  |
| 21 | 53.346 | 0.8 | 1.7725 / 49.62 | element 12 |
| 22 | 10.711 | 3.326 | air |  |
| 23 | 32.321 | 2.734 | 1.6727 / 32.17 | element 13 |
| 24 | -22.395 | 1.258 | air |  |
| 25 | -16.957 | 0.8 | 1.7432 / 49.29 | element 14 |
| 26 | -168.879 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.6918E-05 | -1.6655E-07 | 3.7966e-09 | -4.1683e-11 |
| 15 | 0 | 3.2039E-05 | -1.3989E-07 | 3.4015e-09 | -4.1795e-11 |
| 26 | 0 | -7.9128E-05 | -1.1801E-07 | -5.6666e-09 | 4.5083e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.033 | mm | 0.184 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.495 | mm | 0.09 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 101.564 | mm | 0.406 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 244.108 | mm | 0.976 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
