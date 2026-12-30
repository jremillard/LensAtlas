# Zoom lens, 18 elements, 18.576 to 291.016 mm, f/3.58 to 6.36

- lens: US9523843B2/embodiment-1
- source: US9523843B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.576 to 291.016
- f_number: 3.58 to 6.36
- half_field_deg: 38.75 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 18 elements and 3 aspheric surfaces. The focal length is 18.576 to
291.016 mm at f/3.58 to 6.36, with a half field of 38.75 to 2.75 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 18.57581 | 3.58467 | 38.753 | 2.1208 | 23.6913 | 10.0165 | 38.023282 |
| 2 | 134.79308 | 6.30198 | 5.90773 | 50.6723 | 7.8073 | 3.1101 | 85.338267 |
| 3 | 291.01598 | 6.35739 | 2.7455 | 62.6701 | 1.8 | 2.9 | 92.608069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.0206 | 1.8 | 1.903658 / 31.31 | element 1 |
| 2 | 61.2968 | 9.0132 | 1.4565 / 90.27 | element 2 |
| 3 | -505.7797 | 0.1 | air |  |
| 4 | 56.5708 | 6.566 | 1.603001 / 65.44 | element 3 |
| 5 | 263.1448 | d5 | air |  |
| 6 | 107.6633 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 79.4357 | 1.2 | 1.816 / 46.62 | element 5 |
| 8 | 12.5498 | 5.8961 | air |  |
| 9 | -28.1361 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 76.8103 | 0.1 | air |  |
| 11 | 29.033 | 5.0805 | 1.84666 / 23.78 | element 7 |
| 12 | -28.2941 | 0.7021 | air |  |
| 13 | -20.3234 | 1 | 1.788001 / 47.37 | element 8 |
| 14 | 328.3222 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 38.5144 | 4.3804 | 1.52751 / 66.72 | element 9 |
| 17 | -31.0868 | 0.1 | air |  |
| 18 | 24.8278 | 5.7092 | 1.497 / 81.64 | element 10 |
| 19 | -22.4849 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | -1199.4167 | 3 | air |  |
| 21 | -52.5575 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -56.7769 | 1 | 1.772499 / 49.6 | element 13 |
| 23 | 32.9354 | 1.9482 | 1.805181 / 25.42 | element 14 |
| 24 | 83.4259 | d24 | air |  |
| 25 | 38.1701 | 5.1517 | 1.6779 / 54.89 | element 15, asphere |
| 26 | -30.3075 | 0.1 | air |  |
| 27 | 119.1216 | 5.7937 | 1.51179 / 49.72 | element 16 |
| 28 | -16.9262 | 1 | 1.87878 / 41.73 | element 17 |
| 29 | 40.2625 | 0.7994 | air |  |
| 30 | 88.7687 | 4.0188 | 1.49797 / 53.26 | element 18 |
| 31 | -31.8725 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.236E-06 | 2.6807E-08 | -2.8568E-10 | 8.9611E-13 |
| 21 | 0 | 8.3968E-06 | 4.9005E-09 | 0 | 0 |
| 25 | 0 | -1.0594E-05 | 2.6037E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.57581 | mm | 0.0743 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02328 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.753 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 134.79308 | mm | 0.539 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 85.33826 | mm | 0.341 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 291.01598 | mm | 1.16 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.60805 | mm | 0.37 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
