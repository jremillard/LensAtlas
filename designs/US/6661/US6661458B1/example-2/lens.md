# Zoom lens, 13 elements, 18.5 to 53.5 mm, f/2.81 to 3.96

- lens: US6661458B1/example-2
- source: US6661458B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 2.81 to 3.96
- half_field_deg: 32.04 to 11.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus and image pickup
apparatus system". It has 13 elements and 3 aspheric surfaces. The focal length is 18.5 to 53.5 mm
at f/2.81 to 3.96, with a half field of 32.04 to 11.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 2.81 | 32.04 | 1 | 14.1294 | 1.5282 | 32.33222 |
| 2 | 36 | 3.33 | 16.675 | 12.8541 | 5.5434 | 0.8171 | 42.366067 |
| 3 | 53.5 | 3.96 | 11.44 | 15.353 | 0.6 | 0.2548 | 54.832036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.7389 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 69.4007 | 1 | air |  |
| 3 | 81.783 | 5.4044 | 1.497 / 81.54 | element 2 |
| 4 | -240.7085 | 0.15 | air |  |
| 5 | 31.5808 | 6.6647 | 1.48749 / 70.23 | element 3 |
| 6 | 225.9348 | d6 | air |  |
| 7 | 255.1775 | 1 | 1.6779 / 50.72 | element 4, asphere |
| 8 | 13.4766 | 7.4169 | air |  |
| 9 | -18.6935 | 1 | 1.651 / 56.16 | element 5 |
| 10 | 20.1134 | 5.5 | 1.76182 / 26.52 | element 6 |
| 11 | -41.7043 | 2.0936 | air |  |
| 12 | -13.6212 | 1.2 | 1.6968 / 55.53 | element 7 |
| 13 | -19.0972 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 18.3444 | 4.5 | 1.48749 / 70.23 | element 8 |
| 16 | -59.4498 | 2.6406 | air |  |
| 17 | 35.136 | 1.8617 | 1.48749 / 70.23 | element 9, asphere |
| 18 | 72.7417 | 1.4824 | air |  |
| 19 | -29.313 | 1.2 | 1.72825 / 28.46 | element 10 |
| 20 | 82.3092 | d20 | air |  |
| 21 | 29.101 | 4 | 1.71299 / 53.87 | element 11 |
| 22 | -30.9717 | 2.3761 | air |  |
| 23 | -32.8057 | 1.2 | 1.834 / 37.16 | element 12 |
| 24 | 296.9783 | 2.5266 | air | asphere |
| 25 | -1240.351 | 3.5 | 1.48749 / 70.23 | element 13 |
| 26 | -22.6039 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | 2.339E-05 | -2.85795E-08 | 7.18675E-11 | 5.36999E-13 |
| 17 | -3.02773 | -1.03541E-05 | -8.91353E-08 | -4.8565E-10 | -1.89977E-12 |
| 24 | -8 | 4.89123E-05 | 4.14514E-08 | -4.65015E-10 | 3.92644E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.33 | mm | 0.129 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.37 | mm | 0.169 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.83 | mm | 0.219 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
