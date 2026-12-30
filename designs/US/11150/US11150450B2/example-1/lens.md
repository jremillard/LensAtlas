# Zoom lens, 17 elements, 19.055 to 269.11 mm, f/3.59 to 6.83

- lens: US11150450B2/example-1
- source: US11150450B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.055 to 269.11
- f_number: 3.59 to 6.83
- half_field_deg: 36.69 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 17 elements and 3 aspheric surfaces. The focal length is 19.055 to 269.11 mm at
f/3.59 to 6.83, with a half field of 36.69 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.055 | 3.587 | 36.694 | 2.285 | 32.332 | 1.576 | 5.91 | 3.076 | 26.752524 |
| 2 | 72.464 | 5.2 | 11.087 | 33.601 | 9.971 | 4.737 | 2.749 | 6.815 | 52.969719 |
| 3 | 269.11 | 6.834 | 3.02 | 67.323 | 1.313 | 4.968 | 2.517 | 1.973 | 89.582485 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.707 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 81.661 | 9.873 | 1.48749 / 70.44 | element 2 |
| 3 | -423.32 | 0.131 | air |  |
| 4 | 67.807 | 6.626 | 1.497 / 81.61 | element 3 |
| 5 | 212.196 | d5 | air |  |
| 6 | 80.374 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 16.407 | 8.163 | air |  |
| 8 | -34.026 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 80.604 | 0.131 | air |  |
| 10 | 35.713 | 5.334 | 1.84666 / 23.78 | element 6 |
| 11 | -40.356 | 1.939 | air |  |
| 12 | -24.568 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | -297.425 | d13 | air |  |
| 14 | 23.382 | 3.95 | 1.58313 / 59.46 | element 8, asphere |
| 15 | -155.086 | 1.829 | air | asphere |
| 16 | infinity | 4.277 | air | stop |
| 17 | 61.676 | 1.182 | 1.84666 / 23.78 | element 9 |
| 18 | 18.826 | 5.609 | 1.497 / 81.61 | element 10 |
| 19 | -37.572 | d19 | air |  |
| 20 | -124.038 | 1.182 | 1.7725 / 49.62 | element 11 |
| 21 | 13.52 | 3.791 | 1.68893 / 31.16 | element 12 |
| 22 | 51.183 | d22 | air | asphere |
| 23 | 545.445 | 2.688 | 1.8061 / 33.27 | element 13 |
| 24 | -40.132 | 3.034 | air |  |
| 25 | 22.964 | 5.13 | 1.48749 / 70.44 | element 14 |
| 26 | -32.001 | 1.313 | 1.84666 / 23.78 | element 15 |
| 27 | -173.271 | d27 | air |  |
| 28 | 188.055 | 2.083 | 1.76182 / 26.61 | element 16 |
| 29 | -56.446 | 1.182 | 1.7725 / 49.62 | element 17 |
| 30 | 33.481 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -8.7198E-06 | 9.409E-08 | -1.3584E-09 | 1.4916E-11 | -2.8479E-14 |
| 15 | 0 | 1.2313E-05 | 6.2655E-08 | -5.7934E-10 | 7.7155E-12 | 0 |
| 22 | 0 | -9.8578E-06 | 1.2231E-08 | -8.13E-10 | 4.814E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.055 | mm | 0.0762 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.754 | mm | 0.107 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 72.464 | mm | 0.29 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 269.11 | mm | 1.08 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
