# Zoom lens, 18 elements, 18.5 to 105 mm, f/3.51 to 5.79

- lens: US8238039B2/example-4
- source: US8238039B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 105
- f_number: 3.51 to 5.79
- half_field_deg: 39.13 to 7.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 105 mm at f/3.51 to
5.79, with a half field of 39.13 to 7.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.51 | 39.13 | 2.113 | 26.546 | 6.95 | 38.049872 |
| 2 | 65 | 5.1 | 12.16 | 31.473 | 6.189 | 2.036 | 69.579191 |
| 3 | 105 | 5.79 | 7.62 | 42.677 | 1.8 | 1.45 | 82.341865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.6433 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 72.6601 | 6.3104 | 1.48749 / 70.23 | element 2 |
| 3 | -931.1892 | 0.1 | air |  |
| 4 | 56.0747 | 4.9593 | 1.658441 / 50.88 | element 3 |
| 5 | 191.8276 | d5 | air |  |
| 6 | 114.9754 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 73.7929 | 1.2 | 1.804 / 46.57 | element 5 |
| 8 | 14.5527 | 7.7748 | air |  |
| 9 | -30.0224 | 1 | 1.804398 / 39.58 | element 6 |
| 10 | 47.7644 | 0.1 | air |  |
| 11 | 35 | 4.2146 | 1.84666 / 23.78 | element 7 |
| 12 | -32.953 | 1.1617 | air |  |
| 13 | -19.9264 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -42.0535 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 44.6991 | 2.7606 | 1.516798 / 64.19 | element 9 |
| 17 | -34.8394 | 0.1 | air |  |
| 18 | 28.4488 | 3.3997 | 1.497 / 81.61 | element 10 |
| 19 | -28.2321 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | -119.4787 | 3 | air |  |
| 21 | -35.4985 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -35.758 | 1 | 1.5168 / 64.1 | element 13 |
| 23 | 29.9881 | 1.6238 | 1.84666 / 23.78 | element 14 |
| 24 | 43.5041 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 232.2663 | 3.2 | 1.51612 / 64.03 | element 15, asphere |
| 27 | -32.1872 | 0.5 | air |  |
| 28 | 90 | 2.9876 | 1.563839 / 60.67 | element 16 |
| 29 | -49.4149 | 1.3 | 1.85026 / 32.35 | element 17 |
| 30 | 60.9686 | 1.3389 | air |  |
| 31 | -285.1808 | 3.6098 | 1.48749 / 70.4 | element 18 |
| 32 | -25.0178 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5237E-05 | -2.254E-08 | 5.163E-12 | 2.2529E-13 |
| 21 | 7.6305 | 3.2618E-05 | 6.913E-08 | 6.9231E-10 | 0 |
| 26 | -184.0712 | -2.5881E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.05 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.578 | mm | 0.278 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.342 | mm | 0.329 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
