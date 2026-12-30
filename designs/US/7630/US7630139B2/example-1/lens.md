# Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.49

- lens: US7630139B2/example-1
- source: US7630139B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.743 to 32.255
- f_number: 3.5 to 5.49
- half_field_deg: 38.62 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 13 elements and 3 aspheric surfaces. The focal length is 4.743 to 32.255
mm at f/3.5 to 5.49, with a half field of 38.62 to 6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.743 | 3.5 | 38.622 | 13.3206 | 0.6088 | 9.1727 | 0.7152 | 10.7428 | 0.5023 |
| 2 | 13.414 | 3.819 | 14.531 | 5.0881 | 12.3146 | 5.6993 | 3.5247 | 7.9332 | 0.499689 |
| 3 | 32.255 | 5.49 | 6.168 | 1.1747 | 20.9274 | 1 | 9.4833 | 1.9747 | 0.486827 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.245 | 0.7 | 1.85135 / 40.1 | element 1 |
| 2 | 9.751 | 3.34 | air | asphere |
| 3 | infinity | 13.55 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 13.448 | 2 | 1.84666 / 23.8 | element 2 |
| 6 | 54.819 | 0.6 | 1.90366 / 31.3 | element 3 |
| 7 | 13.002 | d7 | air |  |
| 8 | 26.102 | 0.6 | 1.84666 / 23.8 | element 4 |
| 9 | 11.458 | 2.85 | 1.72916 / 54.7 | element 5 |
| 10 | -47.679 | 0.1 | air |  |
| 11 | 20.173 | 1.62 | 1.72916 / 54.7 | element 6 |
| 12 | -1306.596 | d12 | air |  |
| 13 | -16.096 | 0.92 | 1.94595 / 18 | element 7 |
| 14 | -6.817 | 0.6 | 1.883 / 40.8 | element 8 |
| 15 | 14.752 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 5.887 | 1.35 | 1.8042 / 46.5 | element 9 |
| 18 | 10.616 | 0.19 | air |  |
| 19 | 7.161 | 0.75 | 1.8061 / 40.7 | element 10 |
| 20 | 3.454 | 3.75 | 1.497 / 81.6 | element 11 |
| 21 | -20.703 | 1.57 | air |  |
| 22 | -6.025 | 0.7 | 1.607 / 27.1 | element 12 |
| 23 | -268.109 | d23 | air | asphere |
| 24 | 14.987 | 2.15 | 1.53048 / 55.7 | element 13, asphere |
| 25 | -18.498 | d25 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.2818E-04 | -1.0863E-06 | 8.176E-09 | -1.8561E-10 |
| 23 | 0 | 9.7803E-04 | -1.0548E-06 | 5.4289E-07 | -8.9569E-08 |
| 24 | 0 | -6.8701E-09 | 3.579E-08 | -1.8047E-07 | 6.0633E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.743 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.414 | mm | 0.0537 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 32.255 | mm | 0.129 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
