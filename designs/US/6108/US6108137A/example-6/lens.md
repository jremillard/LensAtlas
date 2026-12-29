# Zoom lens, 7 elements, 28.8 to 54.42 mm, f/3.7

- lens: US6108137A/example-6
- source: US6108137A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 54.42
- f_number: 3.7
- half_field_deg: 37.8 to 21.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 28.8 to 54.42 mm at f/3.7, with a half field of 37.8 to 21.31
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.7 | 37.795 | 1.4961 | 8.643 | 7.853838 |
| 2 | 34.91 | 3.7 | 31.755 | 3.6316 | 6.3995 | 12.701877 |
| 3 | 43.64 | 3.7 | 26.01 | 5.4939 | 4.1413 | 19.726516 |
| 4 | 54.42 | 3.7 | 21.31 | 7.1302 | 2.2442 | 28.275365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.7251 | 1.122 | 1.834 / 37.35 | element 1 |
| 2 | -43.6376 | 0.125 | air |  |
| 3 | 23.3116 | 3.74 | 1.48749 / 70.45 | element 2 |
| 4 | -33.2582 | d4 | air |  |
| 5 | infinity | 2.494 | air | stop |
| 6 | -12.4066 | 3.74 | 1.48749 / 70.45 | element 3 |
| 7 | -35.0871 | 0.436 | air |  |
| 8 | 33.3344 | 1.87 | 1.8061 / 33.27 | element 4 |
| 9 | 13.4682 | 4.925 | 1.6968 / 55.48 | element 5 |
| 10 | -16.6331 | d10 | air | asphere |
| 11 | -34.8565 | 2.494 | 1.80518 / 25.46 | element 6, asphere |
| 12 | -31.662 | 2.743 | air |  |
| 13 | -13.886 | 1.122 | 1.6968 / 55.48 | element 7 |
| 14 | 193.6885 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1.6993 | 1.10555E-04 | 3.35123E-07 | -2.67452E-10 | 4.1829E-11 |
| 11 | -0.9945 | 4.7071E-05 | 1.43544E-08 | -3.11084E-10 | 3.43313E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8548 | mm | 0.0314 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 34.91 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.7029 | mm | 0.0508 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 43.64 | mm | 0.175 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.7281 | mm | 0.0789 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 54.42 | mm | 0.218 | printed | lens table of Example 6 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 28.2781 | mm | 0.113 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
