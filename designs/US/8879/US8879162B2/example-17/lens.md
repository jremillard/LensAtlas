# Zoom lens, 7 elements, 4.52 to 17.33 mm, f/2.91 to 6.41

- lens: US8879162B2/example-17
- source: US8879162B2
- example: Example 17, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52 to 17.33
- f_number: 2.91 to 6.41
- half_field_deg: 44.92 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.52 to 17.33 mm at
f/2.91 to 6.41, with a half field of 44.92 to 11.95 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.52 | 2.91 | 44.925 | 11.62 | 2.57 | 2.57 |
| 2 | 8.62 | 4.08 | 23.595 | 5 | 7.61 | 2.19 |
| 3 | 17.33 | 6.41 | 11.945 | 0.95 | 17.07 | 2.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.631 | 0.1 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 4.562 | 1.59 | air | asphere |
| 3 | 6.722 | 1.45 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 10.644 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.486 | 1.43 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -12.734 | 0.1 | air | asphere |
| 8 | 6.541 | 1.31 | 1.58313 / 59.38 | element 4 |
| 9 | -13.845 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.043 | d10 | air |  |
| 11 | -56.052 | 1.7 | 1.5311 / 55.91 | element 6 |
| 12 | -7.131 | d12 | air | asphere |
| 13 | -20 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 14 | -20 | 0.35 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.42149E-04 | -2.17388E-05 | 1.54302E-07 | 0 |
| 2 | -0.61 | 6.07843E-04 | 5.34815E-05 | 3.08827E-08 | 0 |
| 3 | 0 | -1.0983E-03 | 0 | 0 | 0 |
| 4 | 0 | -1.16616E-03 | -1.57027E-05 | 2.30965E-07 | -2.9244E-08 |
| 6 | -0.509 | -7.13132E-04 | -9.48462E-06 | -4.45919E-06 | 0 |
| 7 | 0 | 5.91213E-04 | -2.3397E-05 | -3.72235E-06 | 0 |
| 12 | 0 | 9.60394E-04 | -2.39826E-05 | 5.5928E-07 | 1.84502E-09 |
| 13 | 0 | 3.00631E-04 | -7.68117E-05 | 2.34649E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 8.62 | mm | 0.0345 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 17.33 | mm | 0.0693 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
