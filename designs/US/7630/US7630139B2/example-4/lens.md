# Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.71

- lens: US7630139B2/example-4
- source: US7630139B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.743 to 32.255
- f_number: 3.5 to 5.71
- half_field_deg: 38.34 to 6.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 13 elements and 4 aspheric surfaces. The focal length is 4.743 to 32.255
mm at f/3.5 to 5.71, with a half field of 38.34 to 6.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.743 | 3.5 | 38.344 | 15.7224 | 0.5813 | 3.5781 | 7.3623 | 1.246 | 0.497589 |
| 2 | 13.414 | 4.436 | 14.537 | 7.0198 | 10.1911 | 2.6708 | 4.1109 | 4.4974 | 0.497484 |
| 3 | 32.255 | 5.705 | 6.213 | 0.6203 | 18.2614 | 1 | 0.8 | 7.8083 | 0.496862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.982 | 0.7 | 1.85135 / 40.1 | element 1 |
| 2 | 11.768 | 3.9 | air | asphere |
| 3 | infinity | 15.4 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 23.326 | 2.13 | 1.92286 / 20.9 | element 2 |
| 6 | -117.343 | 0.6 | 1.71736 / 29.5 | element 3 |
| 7 | 16.15 | d7 | air |  |
| 8 | 20.673 | 2.56 | 1.62299 / 58.1 | element 4 |
| 9 | -13.212 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | -52.878 | 0.1 | air |  |
| 11 | 22.525 | 1.56 | 1.72916 / 54.7 | element 6 |
| 12 | -67.109 | d12 | air |  |
| 13 | -12.096 | 0.6 | 1.7433 / 49.2 | element 7 |
| 14 | 4.474 | 1.2 | 1.92286 / 20.9 | element 8 |
| 15 | 7.56 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 4.847 | 6 | 1.497 / 81.6 | element 9 |
| 18 | -4.516 | 0.4 | 1.81474 / 37 | element 10 |
| 19 | -24.761 | 0.1 | air | asphere |
| 20 | 13.489 | 1.66 | 1.58913 / 61.2 | element 11 |
| 21 | -12.367 | d21 | air |  |
| 22 | -12.497 | 0.4 | 1.713 / 53.9 | element 12 |
| 23 | 14.547 | d23 | air |  |
| 24 | -54.952 | 1.5 | 1.607 / 27.1 | element 13, asphere |
| 25 | -9.727 | 0.5 | air | asphere |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.0052E-05 | -5.8498E-07 | 4.9028E-09 | -4.2864E-11 |
| 19 | 0 | 1.0793E-03 | 5.4093E-05 | -1.7859E-06 | 3.5533E-07 |
| 24 | 0 | -5.9892E-03 | 1.2134E-03 | -7.4232E-05 | 1.4475E-06 |
| 25 | 0 | -1.0626E-02 | 2.1606E-03 | -1.3377E-04 | 2.6619E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.743 | mm | 0.019 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.414 | mm | 0.0537 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 32.255 | mm | 0.129 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
