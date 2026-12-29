# Zoom lens, 8 elements, 39.77 to 141.12 mm, f/5.46 to 15.86

- lens: US6396643B1/example-7
- source: US6396643B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.77 to 141.12
- f_number: 5.46 to 15.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 6
aspheric surfaces. The focal length is 39.77 to 141.12 mm at f/5.46 to 15.86. The table gives 3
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
| 1 | 39.77 | 5.455 | not given | 8.8791 | 7.485523 |
| 2 | 75.17 | 9.052 | not given | 3.6798 | 31.560656 |
| 3 | 141.12 | 15.857 | not given | 0.95 | 76.414134 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.2949 | 0.6 | 1.788 / 47.37 | element 1 |
| 2 | -18.7763 | 0.2 | air |  |
| 3 | 13.5863 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -11.2611 | 0.1732 | air |  |
| 5 | -10.8412 | 0.77 | 1.603 / 65.44 | element 3 |
| 6 | -16.4838 | 2.3981 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 35.3535 | 0.777 | 1.741 / 52.64 | element 4 |
| 9 | 8.669 | 3.2831 | 1.53996 / 59.46 | element 5 |
| 10 | -96.2277 | d10 | air | asphere |
| 11 | -19.0022 | 1.0709 | 1.7859 / 44.2 | element 6, asphere |
| 12 | -148.4968 | 0.9054 | air |  |
| 13 | 35.9954 | 3.997 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -70.5993 | 3.6547 | air | asphere |
| 15 | -9.5288 | 1.2 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -32.0035 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 1.853E-04 | -1.0575E-06 | 3.202E-08 | 2.4877E-09 |
| 11 | 0 | 7.3347E-04 | -1.4938E-05 | 2.0899E-07 | -8.8459E-10 |
| 13 | -14.7077 | -7.4976E-04 | 6.826E-06 | 6.461E-08 | -1.6455E-09 |
| 14 | 0 | -3.1363E-04 | -4.6138E-07 | 6.5908E-08 | -6.1406E-10 |
| 15 | 0 | -5.8257E-06 | 3.5184E-07 | 8.3828E-09 | 9.1122E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.77 | mm | 0.159 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.486 | mm | 0.0299 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 75.17 | mm | 0.301 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.562 | mm | 0.126 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 141.12 | mm | 0.564 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.414 | mm | 0.306 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
