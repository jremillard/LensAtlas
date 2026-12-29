# Zoom lens, 8 elements, 39.301 to 151.77 mm, f/4.64 to 12.87

- lens: US6519095B1/example-1
- source: US6519095B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.301 to 151.77
- f_number: 4.64 to 12.87
- half_field_deg: 28.1 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 39.301 to 151.77 mm at f/4.64 to 12.87, with a half field of
28.1 to 8.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.301 | 4.641 | 28.1 | 1.819 | 9.771 | 7.121107 |
| 2 | 71.95 | 7.188 | 16.35 | 6.834 | 4.758 | 23.970069 |
| 3 | 151.77 | 12.872 | 8.05 | 10.79 | 0.8 | 63.862687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.45 | 3.75 | 1.497 / 81.54 | element 1 |
| 2 | -33.319 | 0.1 | air |  |
| 3 | -36.125 | 1.15 | 1.7725 / 49.6 | element 2 |
| 4 | 60.478 | d4 | air |  |
| 5 | -85.802 | 1 | 1.8061 / 40.92 | element 3 |
| 6 | 28.677 | 1.5 | 1.68893 / 31.07 | element 4 |
| 7 | -558.45 | 1 | air | asphere |
| 8 | infinity | 3 | air | stop |
| 9 | -131.755 | 2.07 | 1.48749 / 70.23 | element 5 |
| 10 | -10.916 | d10 | air |  |
| 11 | -13.805 | 1 | 1.788 / 47.37 | element 6 |
| 12 | -45.382 | 0.5 | air |  |
| 13 | -34.305 | 2.78 | 1.78472 / 25.68 | element 7, asphere |
| 14 | -16.161 | 1.68 | air |  |
| 15 | -10.515 | 1.12 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -38.2 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.5378E-04 | 1.2608E-06 | -5.904E-09 | 1.894E-09 |
| 13 | 0 | 4.2192E-05 | 6.9873E-07 | -6.6353E-09 | -7.5044E-11 |
| 15 | 0 | 3.7256E-05 | 1.0835E-06 | -3.4821E-08 | 4.334E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.301 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.12 | mm | 0.0285 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 71.95 | mm | 0.288 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.969 | mm | 0.0959 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 151.77 | mm | 0.607 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.861 | mm | 0.255 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
