# Zoom lens, 8 elements, 39.769 to 141.534 mm, f/5.17 to 15.73

- lens: US6396643B1/example-8
- source: US6396643B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.769 to 141.534
- f_number: 5.17 to 15.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 7
aspheric surfaces. The focal length is 39.769 to 141.534 mm at f/5.17 to 15.73. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 39.769 | 5.17 | not given | 9.0748 | 7.301299 |
| 2 | 75.165 | 8.724 | not given | 3.7535 | 31.342804 |
| 3 | 141.534 | 15.726 | not given | 0.95 | 76.422999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.4545 | 0.6 | 1.788 / 47.37 | element 1 |
| 2 | -21.6943 | 0.2 | air |  |
| 3 | 13.5496 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -11.9825 | 0 | air | asphere |
| 5 | -11.925 | 0.77 | 1.618 / 63.33 | element 3 |
| 6 | -19.0283 | 3.0296 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 36.2518 | 0.777 | 1.7725 / 49.6 | element 4 |
| 9 | 11.1903 | 3.1091 | 1.53996 / 59.46 | element 5 |
| 10 | -101.216 | d10 | air | asphere |
| 11 | -22.5859 | 0.8372 | 1.7859 / 44.2 | element 6, asphere |
| 12 | 222.3871 | 1.057 | air |  |
| 13 | 29.4642 | 3.6 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -105.1623 | 3.8231 | air | asphere |
| 15 | -9.5833 | 1.2 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -30.6791 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 4 | 0 | -4.7932E-06 | -1.5724E-07 | 8.0268E-09 | -1.2339E-10 |
| 10 | 0 | 2.0724E-04 | -8.1876E-07 | 2.5244E-08 | 2.364E-09 |
| 11 | 0 | 6.4048E-04 | -1.1422E-05 | 1.3099E-07 | -4.0209E-10 |
| 13 | 3.2819 | -7.2041E-04 | 3.9678E-06 | 9.7572E-08 | -1.5487E-09 |
| 14 | 0 | -2.9184E-04 | -1.4884E-06 | 8.599E-08 | -7.396E-10 |
| 15 | 0 | 2.4059E-06 | 2.0338E-07 | 1.7533E-08 | -2.6156E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.769 | mm | 0.159 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.301 | mm | 0.0292 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 75.165 | mm | 0.301 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.342 | mm | 0.125 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 141.534 | mm | 0.566 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.417 | mm | 0.306 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
