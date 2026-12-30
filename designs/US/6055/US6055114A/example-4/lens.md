# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-4
- source: US6055114A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.76 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.76 to 6.12
degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.76 | 1.5 | 6.4908 | 46.896 | 29.266 | 38.138905 |
| 2 | 70 | 2.9 | 16.525 | 24.5154 | 10.8471 | 19.3483 | 10.7209 | 63.407215 |
| 3 | 140 | 2.9 | 8.43 | 46.2698 | 11.8471 | 8.3455 | 4.3761 | 71.287204 |
| 4 | 194 | 2.9 | 6.115 | 54.0949 | 12.8537 | 1.75 | 1.4799 | 71.948045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.7212 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 79.9973 | 1 | air |  |
| 3 | 78.6874 | 11.1 | 1.59319 / 67.87 | element 2 |
| 4 | -562.2914 | 0.1 | air |  |
| 5 | 76.4641 | 5 | 1.6516 / 58.44 | element 3 |
| 6 | 166.1102 | d6 | air |  |
| 7 | 277.8458 | 1.2 | 1.7945 / 45.5 | element 4, asphere |
| 8 | 32.3112 | 6.95 | air |  |
| 9 | -408.4269 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 49.5012 | 4.3 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -52.3364 | 1 | 1.6516 / 58.44 | element 7 |
| 13 | 47.9742 | 3.4 | 1.84666 / 23.83 | element 8 |
| 14 | 186.2512 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 75.418 | 3.3 | 1.59319 / 67.87 | element 9 |
| 17 | infinity | 0.1 | air |  |
| 18 | 66.9041 | 7.45 | 1.603 / 65.42 | element 10 |
| 19 | -49.662 | 1 | 1.834 / 37.35 | element 11 |
| 20 | 649.2389 | d20 | air |  |
| 21 | 78.1592 | 3.4 | 1.7433 / 49.23 | element 12, asphere |
| 22 | -204.6816 | 9.4 | air |  |
| 23 | 92.9839 | 9.9 | 1.49782 / 82.52 | element 13 |
| 24 | -39.5173 | 0.1 | air |  |
| 25 | 208.4392 | 1 | 1.80518 / 25.46 | element 14 |
| 26 | 29.301 | 6.75 | air |  |
| 27 | 88.3424 | 3.5 | 1.84666 / 23.83 | element 15 |
| 28 | -209.221 | 3.85 | air |  |
| 29 | -44.963 | 1 | 1.8042 / 46.51 | element 16 |
| 30 | -82.8618 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 10 | 4.8957E-07 | -1.1938E-09 | 2.0657E-12 | -1.3126E-15 |
| 21 | -0.4296 | -4.7924E-06 | -2.5779E-09 | -6.2679E-13 | -6.4833E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1254 | mm | 0.153 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.385 | mm | 0.254 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.2605 | mm | 0.285 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 71.9208 | mm | 0.288 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is between the third and the fourth lens group and
  moves with the fourth.
